import streamlit as st
from utils.openai_client import generate_stream
from utils.prompts import SCRIPT_SYSTEM, SCRIPT_USER
from utils.errors import handle_openai_error


def generate_script(
    topic: str, audience: str, episode_topic: str, format_: str,
    structure: str, descriptions: str, guest: str = ""
) -> str | None:
    guest_info = f"Гость: {guest}" if guest else ""
    guest_block = (
        "**ГОСТЬ:** [ответ/реплика]\n\n**ВЕДУЩИЙ:** [уточняющий вопрос или реакция]"
        if guest else ""
    )
    user_prompt = SCRIPT_USER.format(
        topic=topic, audience=audience, episode_topic=episode_topic, format=format_,
        guest_info=guest_info, structure=structure, descriptions=descriptions, guest_block=guest_block,
    )
    try:
        return st.write_stream(generate_stream(SCRIPT_SYSTEM, user_prompt))
    except Exception as e:
        handle_openai_error(e)
        return None
