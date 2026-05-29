import httpx
from fastapi import APIRouter, HTTPException
from ...schemas.chat_schema import ChatRequest, ChatResponse
from ...services.ollama_service import ollama_service

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    messages = [{"role": m.role, "content": m.content} for m in request.messages]
    try:
        reply = await ollama_service.chat(messages, model=request.model)
        return ChatResponse(response=reply, model=request.model)
    except httpx.ConnectError:
        raise HTTPException(
            status_code=503,
            detail="Ollama is not running. Start it with: ollama serve",
        )
    except httpx.HTTPStatusError as exc:
        raise HTTPException(
            status_code=exc.response.status_code,
            detail=f"Ollama error: {exc.response.text}",
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
