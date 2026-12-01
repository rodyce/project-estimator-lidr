"""
Primary entry point for the Estimador CAG FastAPI application.

Run with:
  python -m app.main

Or start the server:
  uvicorn app.main:app --host 0.0.0.0 --port 8000

Or use the project script (install first):
  pip install -e .
  estimador-cag
"""
import os
from fastapi import FastAPI
from dotenv import load_dotenv, find_dotenv

# Load environment variables at application start
# This makes .env settings available to ALL modules (llm_service.py, etc.)
load_dotenv(find_dotenv())
from starlette.middleware.cors import CORSMiddleware

from routers.estimations import router


app = FastAPI(
    title="Estimador CAG API",
    description="API for estimating project requirements using AI",
    version="1.0.0"
)

# Configure CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the estimations router with /api/v1 prefix
app.include_router(router)

@app.get("/health", response_model=dict)
async def health_check():
    """
    Health check endpoint to verify service state.
    
    **Response:**
    ```
    {
      "status": "healthy",
      "service": "estimador-cag"
    }
    ```
    """
    return {"status": "healthy", "service": "estimador-cag"}

# This module re-exports the app for use elsewhere
__all__ = ["app"]


def main() -> None:
    print("Hello from Estimador CAG!")
    
    # Verify API key was loaded
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if api_key:
        print("✓ API Key configured successfully")
    else:
        print("⚠ WARNING: No API key found in .env file")

    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000)


if __name__ == "__main__":
    main()

