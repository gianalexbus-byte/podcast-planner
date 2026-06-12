import streamlit as st
from utils.openai_client import generate_stream
from utils.prompts import EPISODE_SYSTEM, EPISODE_USER
from utils.errors import handle_openai_error


def generate_episode_structure(
    topic: str,
    audience: str,
    episode_topic: str,
    format_: str,
    guest: str = "",
    duration: int = 45,
) -> str | None:
    if guest.strip():
        guest_info = f"Гость: {guest}"
    else:
        guest_info = "Формат без гостя (монолог/авторский выпуск)"
    user_prompt = EPISODE_USER.format(
        topic=topic,
        audience=audience,
        episode_topic=episode_topic,
        format=format_,
        duration=duration,
        guest_info=guest_info,
    )
    try:
        return st.write_stream(generate_stream(EPISODE_SYSTEM, user_prompt))
    except Exception as e:
        handle_openai_error(e)
        return None
