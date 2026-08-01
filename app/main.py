from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="ZIA AI - Fiber Laser Service Engineer", version="0.1.0")

class ChatRequest(BaseModel):
    message: str


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/chat")
async def chat(req: ChatRequest):
    # Placeholder response; integrate AI/LLM here
    return {"reply": f"Received: {req.message}"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
