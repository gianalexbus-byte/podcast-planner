import streamlit as st
from openai import OpenAI, APIConnectionError, APITimeoutError, AuthenticationError, RateLimitError
from config.settings import OPENAI_API_KEY, OPENAI_MODEL


@st.cache_resource
def get_client() -> OpenAI:
    if not OPENAI_API_KEY:
        st.error("OPENAI_API_KEY не задан в .env файле")
        st.stop()
    return OpenAI(api_key=OPENAI_API_KEY)


def generate(system_prompt: str, user_prompt: str, temperature: float = 0.8) -> str:
    client = get_client()
    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=temperature,
        timeout=120,
    )
    return response.choices[0].message.content


def generate_stream(system_prompt: str, user_prompt: str, temperature: float = 0.8):
    client = get_client()
    stream = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=temperature,
        stream=True,
        timeout=120,
    )
    for chunk in stream:
        delta = chunk.choices[0].delta.content
        if delta:
            yield delta
