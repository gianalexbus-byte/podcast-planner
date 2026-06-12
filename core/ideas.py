import streamlit as st
from utils.openai_client import generate_stream
from utils.prompts import IDEAS_SYSTEM, IDEAS_USER
from utils.errors import handle_openai_error


def generate_ideas(
    topic: str,
    audience: str,
    format_: str,
    frequency: str,
    count: int = 10,
    expertise: str = "",
    examples: str = "",
) -> str | None:
    expertise_block = f"Экспертиза ведущего: {expertise}\n" if expertise.strip() else ""
    examples_block = f"Примеры успешных подкастов в нише: {examples}\n" if examples.strip() else ""
    user_prompt = IDEAS_USER.format(
        topic=topic,
        audience=audience,
        format=format_,
        frequency=frequency,
        count=count,
        expertise_block=expertise_block,
        examples_block=examples_block,
    )
    try:
        return st.write_stream(generate_stream(IDEAS_SYSTEM, user_prompt))
    except Exception as e:
        handle_openai_error(e)
        return None
