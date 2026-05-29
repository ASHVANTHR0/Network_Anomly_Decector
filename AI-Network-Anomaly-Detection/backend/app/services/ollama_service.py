import httpx
from typing import List, Dict

OLLAMA_BASE_URL = "http://localhost:11434"
DEFAULT_MODEL = "llama3"

SYSTEM_PROMPT = (
    "You are Sentinel AI, a cybersecurity assistant embedded in a network anomaly detection system. "
    "Help analysts understand network threats, interpret anomaly scores, and provide actionable security recommendations. "
    "Be concise, technical, and precise."
)


class OllamaService:
    async def chat(self, messages: List[Dict[str, str]], model: str = DEFAULT_MODEL) -> str:
        payload = {
            "model": model,
            "messages": [{"role": "system", "content": SYSTEM_PROMPT}] + messages,
            "stream": False,
        }
        async with httpx.AsyncClient(timeout=120.0) as client:
            response = await client.post(f"{OLLAMA_BASE_URL}/api/chat", json=payload)
            response.raise_for_status()
            return response.json()["message"]["content"]


ollama_service = OllamaService()
