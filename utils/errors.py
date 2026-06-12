import streamlit as st
from openai import (
    APIConnectionError,
    APITimeoutError,
    AuthenticationError,
    RateLimitError,
    BadRequestError,
)


def handle_openai_error(e: Exception) -> None:
    if isinstance(e, AuthenticationError):
        st.error("Неверный API-ключ OpenAI. Проверьте значение OPENAI_API_KEY в файле .env")
    elif isinstance(e, RateLimitError):
        st.error("Превышен лимит запросов OpenAI. Подождите минуту и попробуйте снова.")
    elif isinstance(e, APITimeoutError):
        st.error("Превышено время ожидания ответа от OpenAI. Попробуйте ещё раз.")
    elif isinstance(e, APIConnectionError):
        st.error("Нет соединения с OpenAI API. Проверьте интернет-подключение.")
    elif isinstance(e, BadRequestError):
        st.error(f"Ошибка запроса к OpenAI: {e.message}")
    else:
        st.error(f"Неизвестная ошибка: {e}")
