from fastapi import FastAPI
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
from agents.graph import build_graph
from agents.autonomous_agent import autonomous_agent

app = FastAPI(title="Industrial Agentic AI")

graph = build_graph()


class TaskRequest(BaseModel):
    messages: list


# -------------------------
# UI
# -------------------------

@app.get("/")
def home():
    return FileResponse("ui/index.html")


# -------------------------
# Multi-agent workflow endpoint
# -------------------------

@app.post("/analyze")
def analyze(req: TaskRequest):
    result = graph.invoke({"task": req.task})
    return result


# -------------------------
# 🔥 TRUE AGENTIC STREAMING
# -------------------------

@app.post("/stream")
def stream(req: TaskRequest):

    def generate():

        try:
            # 🧠 Full conversation history
            messages = req.messages

            # 👇 Convert history to a readable context
            context = ""

            for m in messages:
                role = m["role"].upper()
                content = m["content"]
                context += f"{role}: {content}\n"

            # 🔥 Give entire conversation to agent
            result = autonomous_agent(context)

            # 🔥 Stream response
            for chunk in result.split(" "):
                yield chunk + " "

        except Exception as e:
            yield f"\n❌ Error: {str(e)}"

    return StreamingResponse(
        generate(),
        media_type="text/plain"
    )

