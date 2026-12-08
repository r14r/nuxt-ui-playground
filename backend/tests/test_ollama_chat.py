import asyncio
import json
import threading
import unittest
import time
import tempfile
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from app import main


class FakeOllamaHandler(BaseHTTPRequestHandler):
    seen = []

    def log_message(self, *_args):
        pass

    def _write(self, payload, status=200):
        data = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _write_lines(self, payloads, status=200):
        self.send_response(status)
        self.send_header('Content-Type', 'application/x-ndjson')
        self.end_headers()
        for item in payloads:
            self.wfile.write(json.dumps(item).encode() + b'\n')
            self.wfile.flush()
            time.sleep(0.03)

    def _write_sse(self, payloads, status=200):
        self.send_response(status)
        self.send_header('Content-Type', 'text/event-stream')
        self.end_headers()
        for item in payloads:
            text = '[DONE]' if item == '[DONE]' else json.dumps(item)
            self.wfile.write(f'data: {text}\n\n'.encode())
            self.wfile.flush()
            time.sleep(0.03)

    def do_GET(self):
        self.__class__.seen.append(('GET', self.path, None))
        if self.path == '/api/ps':
            return self._write({'models': []})
        if self.path == '/api/tags':
            return self._write({'models': [{'name': 'llama3.2:1b', 'size': 1200000000}, {'name': 'phi4-mini:latest', 'size': 2400000000}, {'name': 'mistral:latest', 'size': 7000000000}]})
        self._write({'error': 'not found'}, 404)

    def do_POST(self):
        length = int(self.headers.get('Content-Length', '0'))
        body = json.loads(self.rfile.read(length) or b'{}')
        self.__class__.seen.append(('POST', self.path, body))
        if self.path == '/api/show':
            return self._write({'details': {'parameter_size': '1.2B', 'quantization_level': 'Q4_K_M'}})
        if self.path == '/api/chat' and body.get('stream'):
            return self._write_lines([
                {'model': body['model'], 'message': {'role': 'assistant', 'content': 'response '}, 'done': False},
                {'model': body['model'], 'message': {'role': 'assistant', 'content': 'streamed'}, 'done': False},
                {'model': body['model'], 'message': {'role': 'assistant', 'content': ''}, 'done': True, 'prompt_eval_count': 7, 'eval_count': 4},
            ])
        if self.path == '/api/chat':
            return self._write({
                'model': body['model'],
                'message': {'role': 'assistant', 'content': 'response from fake Ollama'},
                'done': True,
                'prompt_eval_count': 7,
                'eval_count': 4,
            })
        if self.path == '/v1/chat/completions' and body.get('stream'):
            return self._write_sse([
                {'choices': [{'delta': {'content': 'nvidia '}}]},
                {'choices': [{'delta': {'content': 'streamed'}}]},
                '[DONE]',
            ])
        self._write({'error': 'not found'}, 404)


class OllamaChatIntegrationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        FakeOllamaHandler.seen.clear()
        cls.server = ThreadingHTTPServer(('127.0.0.1', 0), FakeOllamaHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.original_url = main.OLLAMA_URL
        cls.original_job_url = main.AI_JOB_MANAGER.ollama_url
        main.OLLAMA_URL = f'http://127.0.0.1:{cls.server.server_port}'
        main.AI_JOB_MANAGER.ollama_url = main.OLLAMA_URL

    @classmethod
    def tearDownClass(cls):
        main.OLLAMA_URL = cls.original_url
        main.AI_JOB_MANAGER.ollama_url = cls.original_job_url
        cls.server.shutdown()
        cls.thread.join(timeout=2)

    def setUp(self):
        FakeOllamaHandler.seen.clear()

    def test_chat_hits_ollama_api_chat_without_streaming(self):
        response = main.ai_chat(main.ChatRequest(message='hello', model='llama3.2:1b'))
        self.assertEqual(response['provider'], 'ollama')
        self.assertEqual(response['message']['content'], 'response from fake Ollama')
        posts = [entry for entry in FakeOllamaHandler.seen if entry[0] == 'POST']
        self.assertEqual(len(posts), 1)
        self.assertEqual(posts[0][1], '/api/chat')
        self.assertEqual(posts[0][2]['model'], 'llama3.2:1b')
        self.assertEqual(posts[0][2]['messages'][-1]['content'], 'hello')
        self.assertFalse(posts[0][2]['stream'])

    def test_chat_hits_ollama_api_chat_with_streaming(self):
        response = main.ai_chat_stream(main.ChatRequest(message='stream me', model='llama3.2:1b'))

        async def consume():
            chunks = []
            async for chunk in response.body_iterator:
                chunks.append(chunk.decode() if isinstance(chunk, bytes) else chunk)
            return chunks

        chunks = asyncio.run(consume())
        content = ''.join(chunks)
        self.assertEqual(len(chunks), 3, 'Ollama NDJSON chunks must be forwarded individually')
        self.assertIn('response ', chunks[0])
        self.assertIn('streamed', chunks[1])
        self.assertIn('\"done\": true', chunks[2])
        posts = [entry for entry in FakeOllamaHandler.seen if entry[0] == 'POST']
        self.assertEqual(len(posts), 1)
        self.assertEqual(posts[0][1], '/api/chat')
        self.assertTrue(posts[0][2]['stream'])
        self.assertEqual(posts[0][2]['messages'][-1]['content'], 'stream me')

    def test_chat_config_lists_every_installed_model(self):
        config = main.ai_chat_config()
        self.assertEqual(config['models'], ['llama3.2:1b', 'mistral:latest', 'phi4-mini:latest'])
        self.assertEqual(config['model_count'], 3)
        self.assertTrue(config['stream_endpoint'].endswith('/api/ai/chat/stream'))


    def test_async_job_streams_progress_and_chunks(self):
        job = main.AI_JOB_MANAGER.create_job(prompt='async hello', model='llama3.2:1b', task_type='test')
        events = list(main.AI_JOB_MANAGER.events(job['id']))
        snapshot = main.AI_JOB_MANAGER.snapshot(job['id'])
        self.assertEqual(snapshot['status'], 'completed')
        self.assertEqual(snapshot['output'], 'response streamed')
        self.assertEqual(snapshot['chunks'], 2)
        self.assertEqual(snapshot['generated_tokens'], 4)
        self.assertEqual(snapshot['prompt_tokens'], 7)
        self.assertTrue(any(event['type'] == 'chunk' for event in events))
        self.assertTrue(any(event['type'] == 'done' for event in events))


    def test_async_job_supports_non_streaming_ollama(self):
        job = main.AI_JOB_MANAGER.create_job(prompt='async nonstream', model='llama3.2:1b', task_type='test-nonstream', stream_response=False)
        list(main.AI_JOB_MANAGER.events(job['id']))
        snapshot = main.AI_JOB_MANAGER.snapshot(job['id'])
        self.assertEqual(snapshot['status'], 'completed')
        self.assertEqual(snapshot['output'], 'response from fake Ollama')
        posts = [entry for entry in FakeOllamaHandler.seen if entry[0] == 'POST']
        self.assertEqual(posts[-1][2]['stream'], False)


    def test_async_openai_compatible_job_streams_through_shared_manager(self):
        job = main.AI_JOB_MANAGER.create_job(
            provider='nvidia',
            prompt='check remote model',
            model='nvidia/test',
            task_type='model-check',
            runtime={'base_url': f'http://127.0.0.1:{self.server.server_port}/v1', 'api_key': 'test-secret'},
            stream_response=True,
        )
        events = list(main.AI_JOB_MANAGER.events(job['id']))
        snapshot = main.AI_JOB_MANAGER.snapshot(job['id'])
        self.assertEqual(snapshot['provider'], 'nvidia')
        self.assertEqual(snapshot['prompt'], 'check remote model')
        self.assertEqual(snapshot['status'], 'completed')
        self.assertEqual(snapshot['output'], 'nvidia streamed')
        self.assertTrue(any(event['type'] == 'chunk' for event in events))
        self.assertTrue(any(event['type'] == 'done' for event in events))
        self.assertNotIn('test-secret', json.dumps(snapshot))


    def test_provider_admin_reads_nvidia_config_without_exposing_key(self):
        original = main.NVIDIA_CONFIG_PATH
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'nvidia-config.json'
            path.write_text(json.dumps({
                'models': [{'id':'nvidia/test','model':'nvidia/test','provider':'NVIDIA','base_url':'https://integrate.api.nvidia.com/v1'}],
                'api_keys': {'nvidia': {'name':'NVIDIA_API_KEY','value':'secret-test-key'}}
            }))
            main.NVIDIA_CONFIG_PATH = path
            try:
                providers = main.ai_providers_admin()['items']
                nvidia = next(item for item in providers if item['id'] == 'nvidia')
                self.assertEqual(nvidia['model_count'], 1)
                self.assertTrue(nvidia['api_key_configured'])
                self.assertNotIn('secret-test-key', json.dumps(providers))
                models = main.ai_models_admin()['items']
                configured = next(item for item in models if item['provider'] == 'nvidia' and item['id'] == 'nvidia/test')
                self.assertEqual(configured['status'], 'OK')
                self.assertNotIn('secret-test-key', json.dumps(models))
                self.assertEqual(main._model_status('nvidia', {'model':'x','base_url':'https://example.invalid'}, {'models':[]}), 'NO APIKEY')
                self.assertEqual(main._model_status('nvidia', {'model':'','base_url':'https://example.invalid'}, {}), 'NO NAME')
                self.assertEqual(main._model_status('nvidia', {'model':'x','base_url':''}, {'api_keys':{'nvidia':'secret'}}), 'NO URL')
            finally:
                main.NVIDIA_CONFIG_PATH = original


    def test_ollama_memory_preflight_detects_oom_risk(self):
        original = main._mem_available_bytes
        main._mem_available_bytes = lambda: (2_000_000_000, 'test')
        try:
            result = main._ollama_memory_preflight('llama3.2:1b')
            self.assertEqual(result['status'], 'OOM RISK')
            self.assertGreater(result['estimated_required_bytes'], result['available_bytes'])
            self.assertEqual(result['quantization_level'], 'Q4_K_M')
        finally:
            main._mem_available_bytes = original

    def test_ollama_memory_preflight_allows_sufficient_memory(self):
        original = main._mem_available_bytes
        main._mem_available_bytes = lambda: (8_000_000_000, 'test')
        try:
            result = main._ollama_memory_preflight('llama3.2:1b')
            self.assertEqual(result['status'], 'OK')
            self.assertGreater(result['headroom_bytes'], 0)
        finally:
            main._mem_available_bytes = original

    def test_runtime_config_uses_public_urls(self):
        config = main.runtime_config()
        self.assertEqual(config['version'], main.APP_VERSION)
        self.assertEqual(config['services']['ollama'], main.PUBLIC_OLLAMA_URL)
        self.assertTrue(config['api_docs_url'].endswith('/docs'))


if __name__ == '__main__':
    unittest.main()
