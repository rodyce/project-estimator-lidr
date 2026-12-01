"""
Streamlit chatbot application that integrates with the Estimador CAG API.
This allows users to get software estimation quotes from AI.

Run with: streamlit run app.streamlit_app --server.headless true
"""

import os
import requests
import random
import time

import streamlit as st

# Configuration
API_BASE_URL = os.getenv("FASTAPI_URL", "http://127.0.0.1:8000/api/v1")
STREET_CODE_KEY = os.getenv("ANTHROPIC_API_KEY", "")

st.title("Estimador CAG - Chatbot")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# def send_request(prompt, messages):
#     """Send a request to the Estimador CAG API."""
#     response = requests.post(
#         f"{API_BASE_URL}/estimate",
#         json={"transcription": prompt},
#         headers={"Authorization": f"Bearer {STREET_CODE_KEY}"}
#     )
#     return response.json()


def response_generator(question: str):
    """Receive a streaming response from the LLM."""
    from services.llm_service import send_question_as_stream

    if question is not None:
        for word in send_question_as_stream(question):
            yield word
            time.sleep(0.05)
    else:
        for word in "Hazme una pregunta sobre estimación de software, por favor.".split():
            yield word + ' '
            time.sleep(0.05)


# Welcome message
st.write("""
## Bienvenido al Estimador CAG Chatbot 🤖

Este chatbot puede crear **estimaciones de software** basadas en transcripciones. 
Puedes usarlo para:

- Crear estimaciones desde transcripciones
- Generar presupuestos
- Consultar sobre proyectos de desarrollo
""")


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("What is up?"):
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

# Display assistant response in chat message container
with st.chat_message("assistant"):
    response = st.write_stream(response_generator(prompt))
# Add assistant response to chat history
st.session_state.messages.append({"role": "assistant", "content": response})
