from pydantic import BaseModel, Field

class GenerateRequest(BaseModel):
    prompt: str = Field(
        ...,
        examples=["Explain AI in simple terms"]
    )
    max_new_tokens: int = Field(
        50,
        ge=10,
        le=200,
        examples=[50]
    )

class GenerateResponse(BaseModel):
    generated_text: str
