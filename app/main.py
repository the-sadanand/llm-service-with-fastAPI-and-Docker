import asyncio
from fastapi import FastAPI, Depends, HTTPException
from app.model import get_model
from app.schemas import GenerateRequest, GenerateResponse
from app.auth import verify_api_key

app = FastAPI(title="LLM Service")

@app.get("/health")
async def health():
    return {"status": "ok"}

def run_inference(model, prompt, max_new_tokens):
    if model is None:
        return "TEST_RESPONSE"

    result = model(
        prompt,
        max_new_tokens=max_new_tokens,
        do_sample=True
    )
    return result[0]["generated_text"]

@app.post("/generate", response_model=GenerateResponse)
async def generate(
    request: GenerateRequest,
    api_key: str = Depends(verify_api_key)
):
    model = get_model()
    loop = asyncio.get_event_loop()

    text = await loop.run_in_executor(
        None,
        run_inference,
        model,
        request.prompt,
        request.max_new_tokens
    )

    return GenerateResponse(generated_text=text)
