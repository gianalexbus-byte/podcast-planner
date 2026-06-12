import streamlit as st
from utils.openai_client import generate_stream
from utils.prompts import DESCRIPTIONS_SYSTEM, DESCRIPTIONS_USER
from utils.errors import handle_openai_error


def generate_descriptions(topic: str, audience: str, episode_topic: str, structure: str) -> str | None:
    user_prompt = DESCRIPTIONS_USER.format(
        topic=topic, audience=audience, episode_topic=episode_topic, structure=structure,
    )
    try:
        return st.write_stream(generate_stream(DESCRIPTIONS_SYSTEM, user_prompt))
    except Exception as e:
        handle_openai_error(e)
        return None
