from __future__ import annotations

import json
from typing import Any, Callable
from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from .manager import AIJobManager


class MessageInput(BaseModel):
    role: str
    content: str


class AIJobCreateRequest(BaseModel):
    message: str = Field(min_length=1)
    model: str | None = None
    messages: list[MessageInput] = Field(default_factory=list)
    system_prompt: str | None = None
    task_type: str = "chat"
    metadata: dict[str, Any] = Field(default_factory=dict)
    stream: bool = True


def create_router(manager: AIJobManager, validate_model: Callable[[str], None]) -> APIRouter:
    router = APIRouter(prefix="/api/ai/jobs", tags=["AI async jobs"])

    @router.post("")
    def create_job(req: AIJobCreateRequest):
        model = (req.model or manager.default_model).strip()
        validate_model(model)
        return manager.create_job(
            prompt=req.message,
            model=model,
            messages=[m.model_dump() for m in req.messages],
            system_prompt=req.system_prompt,
            task_type=req.task_type,
            metadata=req.metadata,
            stream_response=req.stream,
        )

    @router.get("/{job_id}")
    def get_job(job_id: str):
        data = manager.snapshot(job_id)
        if not data:
            raise HTTPException(404, "AI job not found")
        return data

    @router.get("/{job_id}/stream")
    def stream_job(job_id: str, after: int = Query(default=0, ge=0)):
        if not manager.get(job_id):
            raise HTTPException(404, "AI job not found")

        def generate():
            for event in manager.events(job_id, after=after):
                yield json.dumps(event, ensure_ascii=False) + "\n"

        return StreamingResponse(generate(), media_type="application/x-ndjson", headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})

    @router.post("/{job_id}/cancel")
    def cancel_job(job_id: str):
        if not manager.cancel(job_id):
            raise HTTPException(404, "AI job not found")
        return {"ok": True, "id": job_id}

    return router
