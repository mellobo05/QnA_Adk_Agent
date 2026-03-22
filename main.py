import os
import uuid
import uvicorn
from dotenv import load_dotenv

load_dotenv()
from fastapi import FastAPI
from pydantic import BaseModel
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from qna_agent.agent import root_agent

app = FastAPI(title="QnA ADK Agent")

session_service = InMemorySessionService()
runner = Runner(
    agent=root_agent,
    app_name="qna_agent",
    session_service=session_service,
)


class QnARequest(BaseModel):
    context: str
    question: str


class QnAResponse(BaseModel):
    answer: str


@app.get("/")
def root():
    return {
        "service": "QnA ADK Agent",
        "model": "gemini-2.5-flash",
        "endpoints": {
            "health": "GET /health",
            "ask": "POST /ask  -  body: { context, question }"
        }
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask", response_model=QnAResponse)
async def ask(request: QnARequest):
    session_id = str(uuid.uuid4())

    await session_service.create_session(
        app_name="qna_agent",
        user_id="user",
        session_id=session_id,
    )

    prompt = f"Context: {request.context}\nQuestion: {request.question}"
    message = types.Content(role="user", parts=[types.Part(text=prompt)])

    answer = ""
    async for event in runner.run_async(
        user_id="user",
        session_id=session_id,
        new_message=message,
    ):
        if event.is_final_response() and event.content and event.content.parts:
            answer = event.content.parts[0].text
            break

    return QnAResponse(answer=answer)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)
