from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass, field
from datetime import datetime, timezone
import json
import math
from pathlib import Path
import threading
import time
import urllib.error
import urllib.request
import uuid
from typing import Any



def _request_error(exc: Exception, provider: str) -> str:
    if isinstance(exc, urllib.error.HTTPError):
        raw = ''
        try:
            raw = exc.read().decode('utf-8', errors='replace')
        except Exception:
            raw = ''
        detail = raw.strip() or str(exc)
        try:
            parsed = json.loads(raw) if raw else {}
            detail = str(parsed.get('error') or parsed.get('detail') or detail)
        except Exception:
            pass
        lowered = detail.lower()
        if provider == 'ollama' and ('signal: killed' in lowered or 'load failed' in lowered or 'llama-server process has terminated' in lowered):
            return f'MODEL LOAD FAILED: {detail}. Likely insufficient memory; run the model memory preflight or choose a smaller model.'
        return f'{provider.upper()} HTTP {exc.code}: {detail}'
    return str(exc)

def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class Job:
    id: str
    model: str
    task_type: str
    prompt: str
    messages: list[dict[str, str]]
    provider: str = "ollama"
    system_prompt: str | None = None
    status: str = "queued"
    phase: str = "queued"
    created_at: str = field(default_factory=_now_iso)
    started_at: str | None = None
    first_token_at: str | None = None
    completed_at: str | None = None
    output: str = ""
    error: str | None = None
    chunks: int = 0
    generated_tokens: int = 0
    prompt_tokens: int | None = None
    tokens_per_second: float | None = None
    estimated_remaining_seconds_low: int | None = None
    estimated_remaining_seconds_high: int | None = None
    total_duration_ns: int | None = None
    load_duration_ns: int | None = None
    prompt_eval_duration_ns: int | None = None
    eval_duration_ns: int | None = None
    last_chunk_at: str | None = None
    done_reason: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)
    runtime: dict[str, Any] = field(default_factory=dict, repr=False)
    stream_response: bool = True
    events: list[dict[str, Any]] = field(default_factory=list)
    next_sequence: int = 1
    cancel_event: threading.Event = field(default_factory=threading.Event, repr=False)
    condition: threading.Condition = field(default_factory=threading.Condition, repr=False)


class AIJobManager:
    def __init__(self, ollama_url: str, default_model: str, data_root: Path):
        self.ollama_url = ollama_url.rstrip("/")
        self.default_model = default_model
        self.data_root = Path(data_root) / "ai-jobs"
        self.stats_path = self.data_root / "stats.json"
        self.jobs: dict[str, Job] = {}
        self.lock = threading.RLock()
        self.stats = self._load_stats()

    def _load_stats(self) -> dict[str, list[dict[str, float]]]:
        if not self.stats_path.exists():
            return {}
        try:
            return json.loads(self.stats_path.read_text(encoding="utf-8"))
        except Exception:
            return {}

    def _save_stats(self) -> None:
        self.data_root.mkdir(parents=True, exist_ok=True)
        tmp = self.stats_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.stats, indent=2, sort_keys=True), encoding="utf-8")
        tmp.replace(self.stats_path)

    def _stats_key(self, job: Job) -> str:
        return f"{job.provider}|{job.model}|{job.task_type}"

    def _history_estimate(self, job: Job) -> tuple[int | None, int | None]:
        history = self.stats.get(self._stats_key(job), [])[-20:]
        if not history:
            return None, None
        outputs = sorted(float(x.get("output_tokens", 0)) for x in history if x.get("output_tokens", 0) > 0)
        if not outputs:
            return None, None
        median = outputs[len(outputs) // 2]
        target_low = max(job.generated_tokens, median * 0.75)
        target_high = max(job.generated_tokens, median * 1.35)
        tps = job.tokens_per_second or 0
        if tps <= 0:
            speeds = sorted(float(x.get("tokens_per_second", 0)) for x in history if x.get("tokens_per_second", 0) > 0)
            tps = speeds[len(speeds) // 2] if speeds else 0
        if tps <= 0:
            return None, None
        low = max(0, math.ceil((target_low - job.generated_tokens) / tps))
        high = max(low, math.ceil((target_high - job.generated_tokens) / tps))
        return low, high

    def _snapshot(self, job: Job) -> dict[str, Any]:
        started = datetime.fromisoformat(job.started_at) if job.started_at else None
        elapsed = (datetime.now(timezone.utc) - started).total_seconds() if started else 0.0
        return {
            "id": job.id,
            "provider": job.provider,
            "model": job.model,
            "task_type": job.task_type,
            "prompt": job.prompt,
            "status": job.status,
            "phase": job.phase,
            "created_at": job.created_at,
            "started_at": job.started_at,
            "first_token_at": job.first_token_at,
            "completed_at": job.completed_at,
            "elapsed_seconds": round(elapsed, 2),
            "output": job.output,
            "error": job.error,
            "chunks": job.chunks,
            "generated_tokens": job.generated_tokens,
            "prompt_tokens": job.prompt_tokens,
            "tokens_per_second": round(job.tokens_per_second, 2) if job.tokens_per_second else None,
            "estimated_remaining_seconds_low": job.estimated_remaining_seconds_low,
            "estimated_remaining_seconds_high": job.estimated_remaining_seconds_high,
            "last_chunk_at": job.last_chunk_at,
            "done_reason": job.done_reason,
            "metadata": job.metadata,
        }

    def _emit(self, job: Job, event_type: str, **payload: Any) -> None:
        with job.condition:
            event = {"sequence": job.next_sequence, "type": event_type, "at": _now_iso(), **payload}
            job.next_sequence += 1
            job.events.append(event)
            if len(job.events) > 2000:
                del job.events[:500]
            job.condition.notify_all()

    def create_job(self, *, prompt: str, model: str | None = None, messages: list[dict[str, str]] | None = None,
                   system_prompt: str | None = None, task_type: str = "chat", metadata: dict[str, Any] | None = None,
                   stream_response: bool = True, provider: str = "ollama", runtime: dict[str, Any] | None = None) -> dict[str, Any]:
        chosen = (model or self.default_model).strip()
        job = Job(
            id=uuid.uuid4().hex,
            model=chosen,
            task_type=task_type,
            prompt=prompt,
            provider=provider,
            messages=list(messages or []),
            system_prompt=system_prompt,
            metadata=dict(metadata or {}),
            runtime=dict(runtime or {}),
            stream_response=stream_response,
        )
        with self.lock:
            self.jobs[job.id] = job
        self._emit(job, "status", status=job.status, phase=job.phase, snapshot=self._snapshot(job))
        threading.Thread(target=self._run, args=(job,), name=f"ai-job-{job.id[:8]}", daemon=True).start()
        return self._snapshot(job)

    def get(self, job_id: str) -> Job | None:
        with self.lock:
            return self.jobs.get(job_id)

    def snapshot(self, job_id: str) -> dict[str, Any] | None:
        job = self.get(job_id)
        return self._snapshot(job) if job else None

    def cancel(self, job_id: str) -> bool:
        job = self.get(job_id)
        if not job:
            return False
        job.cancel_event.set()
        return True

    def events(self, job_id: str, after: int = 0):
        job = self.get(job_id)
        if not job:
            return
        cursor = after
        while True:
            with job.condition:
                available = [event for event in job.events if int(event["sequence"]) > cursor]
                if not available and job.status not in {"completed", "failed", "cancelled"}:
                    job.condition.wait(timeout=1.0)
                    available = [event for event in job.events if int(event["sequence"]) > cursor]
                for event in available:
                    cursor = int(event["sequence"])
                    yield event
                if job.status in {"completed", "failed", "cancelled"} and not [e for e in job.events if int(e["sequence"]) > cursor]:
                    break

    def _set_phase(self, job: Job, phase: str, status: str = "running") -> None:
        job.phase = phase
        job.status = status
        self._emit(job, "status", status=status, phase=phase, snapshot=self._snapshot(job))

    def _run(self, job: Job) -> None:
        job.started_at = _now_iso()
        if job.provider != "ollama":
            self._run_openai_compatible(job)
            return
        generation_start = time.monotonic()
        try:
            self._set_phase(job, "model_loading")
            payload_messages: list[dict[str, str]] = []
            if job.system_prompt:
                payload_messages.append({"role": "system", "content": job.system_prompt})
            payload_messages.extend(job.messages)
            payload_messages.append({"role": "user", "content": job.prompt})
            body = json.dumps({"model": job.model, "messages": payload_messages, "stream": job.stream_response}).encode("utf-8")
            request = urllib.request.Request(f"{self.ollama_url}/api/chat", data=body, method="POST")
            request.add_header("Content-Type", "application/json")
            self._set_phase(job, "prompt_processing")
            with urllib.request.urlopen(request, timeout=1800) as response:
                first = True
                source_lines = response if job.stream_response else [response.read()]
                for raw_line in source_lines:
                    if job.cancel_event.is_set():
                        job.status = "cancelled"
                        job.phase = "cancelled"
                        job.completed_at = _now_iso()
                        self._emit(job, "cancelled", snapshot=self._snapshot(job))
                        return
                    line = raw_line.decode("utf-8").strip()
                    if not line:
                        continue
                    chunk = json.loads(line)
                    if chunk.get("error"):
                        raise RuntimeError(str(chunk["error"]))
                    content = ((chunk.get("message") or {}).get("content") or "")
                    if content:
                        if first:
                            first = False
                            job.first_token_at = _now_iso()
                            generation_start = time.monotonic()
                            self._set_phase(job, "generating")
                        job.output += content
                        job.chunks += 1
                        # Ollama usually yields token-sized chunks; use chunk count live and replace with eval_count when done.
                        job.generated_tokens = max(job.generated_tokens + 1, job.chunks)
                        elapsed_generation = max(0.001, time.monotonic() - generation_start)
                        instantaneous = job.generated_tokens / elapsed_generation
                        job.tokens_per_second = instantaneous if job.tokens_per_second is None else (0.25 * instantaneous + 0.75 * job.tokens_per_second)
                        job.last_chunk_at = _now_iso()
                        low, high = self._history_estimate(job)
                        job.estimated_remaining_seconds_low = low
                        job.estimated_remaining_seconds_high = high
                        self._emit(job, "chunk", content=content, raw=chunk, snapshot=self._snapshot(job))
                    if chunk.get("done"):
                        job.prompt_tokens = chunk.get("prompt_eval_count")
                        job.generated_tokens = int(chunk.get("eval_count") or job.generated_tokens)
                        job.total_duration_ns = chunk.get("total_duration")
                        job.load_duration_ns = chunk.get("load_duration")
                        job.prompt_eval_duration_ns = chunk.get("prompt_eval_duration")
                        job.eval_duration_ns = chunk.get("eval_duration")
                        job.done_reason = chunk.get("done_reason")
                        if job.eval_duration_ns and job.generated_tokens:
                            job.tokens_per_second = job.generated_tokens / (job.eval_duration_ns / 1_000_000_000)
                        break
            job.status = "completed"
            job.phase = "completed"
            job.completed_at = _now_iso()
            job.estimated_remaining_seconds_low = 0
            job.estimated_remaining_seconds_high = 0
            self._emit(job, "done", snapshot=self._snapshot(job))
            # Persist historical ETA data only after clients have received the terminal state.
            # Filesystem I/O must never keep the UI visibly stuck in a transient finalizing phase.
            self._record_stats(job)
        except Exception as exc:
            job.error = _request_error(exc, "ollama")
            job.status = "failed"
            job.phase = "failed"
            job.completed_at = _now_iso()
            self._emit(job, "error", error=job.error, snapshot=self._snapshot(job))

    def _run_openai_compatible(self, job: Job) -> None:
        generation_start = time.monotonic()
        try:
            self._set_phase(job, "model_loading")
            base_url = str(job.runtime.get("base_url") or "").rstrip("/")
            api_key = str(job.runtime.get("api_key") or "")
            if not base_url:
                raise RuntimeError("Provider base URL is not configured")
            if not api_key:
                raise RuntimeError("Provider API key is not configured")

            payload_messages: list[dict[str, str]] = []
            if job.system_prompt:
                payload_messages.append({"role": "system", "content": job.system_prompt})
            payload_messages.extend(job.messages)
            payload_messages.append({"role": "user", "content": job.prompt})
            payload = {
                "model": job.model,
                "messages": payload_messages,
                "temperature": 0.2,
                "max_tokens": int(job.runtime.get("max_tokens") or 512),
                "stream": bool(job.stream_response),
            }
            body = json.dumps(payload).encode("utf-8")
            request = urllib.request.Request(f"{base_url}/chat/completions", data=body, method="POST")
            request.add_header("Content-Type", "application/json")
            request.add_header("Authorization", f"Bearer {api_key}")
            self._set_phase(job, "prompt_processing")

            with urllib.request.urlopen(request, timeout=1800) as response:
                first = True
                if job.stream_response:
                    for raw_line in response:
                        if job.cancel_event.is_set():
                            job.status = "cancelled"
                            job.phase = "cancelled"
                            job.completed_at = _now_iso()
                            self._emit(job, "cancelled", snapshot=self._snapshot(job))
                            return
                        line = raw_line.decode("utf-8", errors="replace").strip()
                        if not line or not line.startswith("data:"):
                            continue
                        payload_text = line[5:].strip()
                        if payload_text == "[DONE]":
                            break
                        chunk = json.loads(payload_text)
                        choices = chunk.get("choices") or []
                        content = ""
                        if choices:
                            delta = choices[0].get("delta") or {}
                            content = delta.get("content") or ""
                        if content:
                            if first:
                                first = False
                                job.first_token_at = _now_iso()
                                generation_start = time.monotonic()
                                self._set_phase(job, "generating")
                            job.output += content
                            job.chunks += 1
                            job.generated_tokens = max(job.generated_tokens + 1, job.chunks)
                            elapsed_generation = max(0.001, time.monotonic() - generation_start)
                            instantaneous = job.generated_tokens / elapsed_generation
                            job.tokens_per_second = instantaneous if job.tokens_per_second is None else (0.25 * instantaneous + 0.75 * job.tokens_per_second)
                            job.last_chunk_at = _now_iso()
                            low, high = self._history_estimate(job)
                            job.estimated_remaining_seconds_low = low
                            job.estimated_remaining_seconds_high = high
                            self._emit(job, "chunk", content=content, raw=chunk, snapshot=self._snapshot(job))
                else:
                    data = json.loads(response.read().decode("utf-8"))
                    choices = data.get("choices") or []
                    content = str(((choices[0].get("message") or {}).get("content") if choices else "") or "")
                    if content:
                        job.first_token_at = _now_iso()
                        self._set_phase(job, "generating")
                        job.output = content
                        job.chunks = 1
                        job.generated_tokens = max(1, len(content.split()))
                        job.last_chunk_at = _now_iso()
                        self._emit(job, "chunk", content=content, raw=data, snapshot=self._snapshot(job))
                    usage = data.get("usage") or {}
                    job.prompt_tokens = usage.get("prompt_tokens")
                    if usage.get("completion_tokens"):
                        job.generated_tokens = int(usage["completion_tokens"])

            job.status = "completed"
            job.phase = "completed"
            job.completed_at = _now_iso()
            job.estimated_remaining_seconds_low = 0
            job.estimated_remaining_seconds_high = 0
            self._emit(job, "done", snapshot=self._snapshot(job))
            self._record_stats(job)
        except Exception as exc:
            job.error = _request_error(exc, job.provider)
            job.status = "failed"
            job.phase = "failed"
            job.completed_at = _now_iso()
            self._emit(job, "error", error=job.error, snapshot=self._snapshot(job))

    def _record_stats(self, job: Job) -> None:
        if not job.tokens_per_second or not job.generated_tokens:
            return
        key = self._stats_key(job)
        history = self.stats.setdefault(key, [])
        history.append({
            "output_tokens": float(job.generated_tokens),
            "tokens_per_second": float(job.tokens_per_second),
            "prompt_tokens": float(job.prompt_tokens or 0),
        })
        self.stats[key] = history[-50:]
        try:
            self._save_stats()
        except Exception:
            pass
