import streamlit as st
from utils.openai_client import generate_stream
from utils.prompts import CONTENT_PLAN_SYSTEM, CONTENT_PLAN_USER
from utils.errors import handle_openai_error


def generate_content_plan(topic: str, audience: str, period: str, frequency: str, ideas: str) -> str | None:
    user_prompt = CONTENT_PLAN_USER.format(
        topic=topic, audience=audience, period=period, frequency=frequency, ideas=ideas,
    )
    try:
        return st.write_stream(generate_stream(CONTENT_PLAN_SYSTEM, user_prompt))
    except Exception as e:
        handle_openai_error(e)
        return None
