import os
from dotenv import load_dotenv, find_dotenv
from anthropic import Anthropic

load_dotenv(find_dotenv())

from context.examples import ESTIMATION_EXAMPLES

class LLMResponse:
    """Class to represent the response from the LLM."""
    def __init__(self, estimation: str, model: str, provider: str):
        self.estimation = estimation
        self.model = model
        self.provider = provider

def send_question(question: str) -> LLMResponse:
    """Send a question to the LLM and return the response."""

    if os.getenv("LLM_PROVIDER") == "anthropic":
        return send_question_to_anthropic(question)

    raise ValueError(f"Unsupported LLM provider {os.getenv('LLM_PROVIDER')}. Please set LLM_PROVIDER to 'anthropic' in your .env file.")


def send_question_as_stream(question: str):
    """Send a question to the LLM and return a streaming response."""
    
    if os.getenv("LLM_PROVIDER") == "anthropic":
        return send_question_to_anthropic_as_stream(question)

    raise ValueError(f"Unsupported LLM provider {os.getenv('LLM_PROVIDER')}. Please set LLM_PROVIDER to 'anthropic' in your .env file.")


def send_question_to_anthropic(question: str) -> LLMResponse:
    # Initialize the Anthropic client (API key is loaded from .env)
    client = Anthropic()

    # Build context from estimation examples - combine system prompt with examples
    system_message = "Eres un experto en estimación de software. Aquí tienes algunos ejemplos recientes:"
    for example in ESTIMATION_EXAMPLES:
        system_message += f"\n\n--- EJEMPLO:\n{example['meeting_summary']}\n"
        system_message += f"\nEstimación:\n{example['estimation']}"

    # Send the question to the LLM with context in the content
    message = client.messages.create(
        max_tokens=16 * 1024,
        system=system_message,
        messages=[
            {
                "role": "user",
                "content": f"\n\nUsa los ejemplos anteriores para realizar una estimación basada en este nuevo requerimiento:\n{question}"
            }
        ],
        model=os.getenv("LLM_MODEL"),  # e.g. "claude-haiku-5-5"
    )

    # Return the content of the response
    return LLMResponse(
        estimation=message.content[1].text,
        model=message.model,
        provider=os.getenv("LLM_PROVIDER")
    )


def send_question_to_anthropic_as_stream(question: str):
    # Initialize the Anthropic client (API key is loaded from .env)
    client = Anthropic()

    # Build context from estimation examples - combine system prompt with examples
    system_message = "Eres un experto en estimación de software. Aquí tienes algunos ejemplos recientes:"
    for example in ESTIMATION_EXAMPLES:
        system_message += f"\n\n--- EJEMPLO:\n{example['meeting_summary']}\n"
        system_message += f"\nEstimación:\n{example['estimation']}"

    # Send the question to the LLM with context in the content
    with client.messages.stream(
        max_tokens=16 * 1024,
        system=system_message,
        messages=[
            {
                "role": "user",
                "content": f"\n\nUsa los ejemplos anteriores para realizar una estimación basada en este nuevo requerimiento:\n{question}"
            }
        ],
        model=os.getenv("LLM_MODEL"),  # e.g. "claude-haiku-5-5"
    ) as stream:
        for text in stream.text_stream:
            yield text
