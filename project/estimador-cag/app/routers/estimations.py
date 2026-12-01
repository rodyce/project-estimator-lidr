import os

from fastapi import APIRouter
from pydantic import BaseModel

from services.llm_service import send_question

router = APIRouter(prefix="/api/v1", tags=["estimations"])


class EstimationRequest(BaseModel):
    """Request schema for creating an estimation"""
    transcription: str  # Required field containing the transcription text

class EstimationResponse(BaseModel):
    """Response schema for estimation creation"""
    estimation: str
    model: str
    provider: str


@router.post("/estimate")
async def create_estimation(request: EstimationRequest) -> EstimationResponse:
    """
    Creates a new estimation based on transcription.
    
    **Example:**
    
    ```
    curl -X POST "http://localhost:8000/api/v1/estimate" \\
      -H "Content-Type: application/json" \\
      -d '{
        "transcription": "El cliente necesita una aplicación web para gestionar inventarios de productos"
      }'

    **Response:**
    ```
    {
      "estimation": "La estimación es de 10 días",
      "model": "claude-haiku-5-5",
      "provider": "anthropic"
    }
    ```
    """

    estimation = send_question(request.transcription)

    return EstimationResponse(
      estimation=estimation.estimation, model=estimation.model, provider=estimation.provider)
