import json
import threading
from uuid import uuid4

from fastapi import FastAPI
from fastapi.responses import FileResponse, Response, StreamingResponse
from pydantic import BaseModel

from agents.graph import build_graph
from config.settings import get_settings
from memory.session_store import save_session

settings = get_settings()
app = FastAPI(title=settings.app_title)
graph = build_graph()

# Limit concurrent /stream requests to avoid OOM on a single server
_stream_sem = threading.Semaphore(3)

_PHASE_LABELS = {
    "planner": "Planning research strategy",
    "researcher": "Searching arXiv & Semantic Scholar",
    "analyst": "Analysing literature",
    "writer": "Drafting literature review",
    "critic": "Peer reviewing",
}

_PHASE_CONTENT_KEY = {
    "planner": "plan",
    "researcher": "research_summary",
    "analyst": "analysis",
    "writer": "report",
    "critic": "review",
}


class ChatRequest(BaseModel):
    messages: list[dict]
    session_id: str | None = None


@app.get("/health")
def health():
    return {"status": "ok", "version": "2.0"}


@app.get("/")
def home():
    return FileResponse("ui/index.html")


@app.post("/analyze")
def analyze(req: ChatRequest):
    task = _last_user_message(req.messages)
    return graph.invoke({"task": task})


@app.post("/stream")
def stream(req: ChatRequest):
    if not _stream_sem.acquire(blocking=False):
        return Response("Server busy — try again shortly", status_code=429)

    task = _last_user_message(req.messages)
    session_id = req.session_id or uuid4().hex

    def generate():
        last_report = ""
        try:
            yield _sse({"type": "start", "message": "KRAFT 2.0 pipeline starting...", "session_id": session_id})

            for chunk in graph.stream({"task": task}):
                for node_name, node_output in chunk.items():
                    label = _PHASE_LABELS.get(node_name, node_name)
                    yield _sse({"type": "phase_complete", "phase": node_name, "label": label})

                    key = _PHASE_CONTENT_KEY.get(node_name)
                    content = node_output.get(key, "") if key else ""
                    if content:
                        yield _sse({"type": "content", "phase": node_name, "content": content})
                        if node_name == "writer":
                            last_report = content

                    if node_name == "researcher":
                        papers = node_output.get("all_papers") or []
                        if papers:
                            yield _sse({"type": "papers", "papers": papers[:12]})

            save_session(session_id, req.messages, last_report)
            yield _sse({"type": "done"})

        except Exception as exc:
            yield _sse({"type": "error", "message": str(exc)})
        finally:
            _stream_sem.release()

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


def _last_user_message(messages: list[dict]) -> str:
    for m in reversed(messages):
        if m.get("role") == "user":
            return m.get("content", "")
    return ""


def _sse(data: dict) -> str:
    return f"data: {json.dumps(data)}\n\n"

