config 
python -m venv venv
source venv/bin/activate  # windows : venv\Scripts\activate
pip install fastapi uvicorn pydantic
pip install langchain openai  # For the future, if you want to add LLM

# LSS Mini-MVP

A mini multi-agent orchestration system with daily cost governance.

## Features
- Multi-agent routing (Agent A real, Agent B mock)
- Daily cost cap ($35) with HTTP 403 response
- Health endpoint (/health)
- Simple FastAPI backend, ready for extension with LLM

## Run Locally
```bash
pip install -r requirements.txt
uvicorn main:app --reload
