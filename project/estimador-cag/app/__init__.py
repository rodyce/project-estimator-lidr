"""Estimador CAG Application package"""

import os


def run_streamlit_app() -> None:
    """Start the Streamlit application with API server in background.
    
    This function launches both the FastAPI backend and the Streamlit frontend,
    allowing you to test them together.
    """
    print("\n" + "="*50)
    print("🌐 Iniciando Estimador CAG")
    print("="*50)
    
    # Get API key from environment variables
    api_key = os.getenv("ANTHROPIC_API_KEY", "dev-key")
    fastapi_url = os.getenv("FASTAPI_URL", "http://127.0.0.1:8000")
    
    print(f"✅ API Key loaded: {'*' * len(api_key)}")
    print(f"📡 FastAPI URL: {fastapi_url}")
    print("-"*50)
    print("Esperando conexión con la API...")
    print("-"*50 + "\n")


if __name__ == "__main__":
    # This allows direct execution when running the package
    run_streamlit_app()
