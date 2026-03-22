# QnA ADK Agent

A Question & Answer AI agent built with [Google Agent Development Kit (ADK)](https://google.github.io/adk-docs/) and Gemini 2.5 Flash, deployed on Cloud Run.

## What it does

Given a **context** and a **question**, the agent returns a concise answer based solely on the provided context. If the answer cannot be found in the context, it responds gracefully.

## Tech Stack

- **Framework:** Google ADK
- **Model:** Gemini 2.5 Flash
- **Server:** FastAPI + Uvicorn
- **Deployment:** Google Cloud Run

## Project Structure

```
QnA_Adk_Agent/
├── qna_agent/
│   ├── __init__.py
│   └── agent.py        # ADK agent definition
├── main.py             # FastAPI HTTP wrapper
├── Dockerfile
└── requirements.txt
```

## API Endpoints

| Method | Endpoint  | Description          |
|--------|-----------|----------------------|
| GET    | `/`       | Service info         |
| GET    | `/health` | Health check         |
| POST   | `/ask`    | Ask a question       |

### Example Request

```bash
curl -X POST https://<your-cloud-run-url>/ask \
  -H "Content-Type: application/json" \
  -d '{
    "context": "The Eiffel Tower was constructed from 1887 to 1889 in Paris, France.",
    "question": "When was the Eiffel Tower built?"
  }'
```

### Example Response

```json
{
  "answer": "The Eiffel Tower was constructed from 1887 to 1889."
}
```

## Local Setup

```bash
# Create virtual environment
uv venv --python 3.12
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# Install dependencies
uv pip install -r requirements.txt

# Create .env file
echo "GOOGLE_GENAI_USE_VERTEXAI=0" > .env
echo "GOOGLE_API_KEY=your_api_key_here" >> .env

# Run locally
python main.py
```

Server starts at `http://localhost:8080`.

## Deploy to Cloud Run

```bash
gcloud run deploy qna-adk-agent \
  --source . \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars GOOGLE_GENAI_USE_VERTEXAI=0,GOOGLE_API_KEY=your_api_key_here \
  --project=your-project-id
```

## Live Demo

**Cloud Run URL:** https://qna-adk-agent-869329599907.us-central1.run.app
