from fastapi import APIRouter
from pydantic import BaseModel
import requests

router = APIRouter()

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

class ChatRequest(BaseModel):
    message: str

@router.post("/ai/chat")
def chat(request: ChatRequest):

    prompt = f"""
You are FlipAssist AI, an ecommerce shopping assistant.

User Question:
{request.message}

Give a helpful answer.
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    data = response.json()

    return {
        "answer": data["response"]
    }