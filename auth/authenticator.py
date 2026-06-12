import yaml
import streamlit as st
import streamlit_authenticator as stauth
from yaml.loader import SafeLoader
from config.settings import CREDENTIALS_FILE, SECRET_KEY, COOKIE_EXPIRY_DAYS


def load_config() -> dict:
    with open(CREDENTIALS_FILE) as f:
        return yaml.load(f, Loader=SafeLoader)


def save_config(config: dict) -> None:
    with open(CREDENTIALS_FILE, "w") as f:
        yaml.dump(config, f, default_flow_style=False, allow_unicode=True)


def get_authenticator():
    config = load_config()
    authenticator = stauth.Authenticate(
        config["credentials"],
        config["cookie"]["name"],
        config["cookie"]["key"],
        config["cookie"]["expiry_days"],
    )
    return authenticator, config


def render_login_page():
    st.title("Контент-планер подкастов")
    st.markdown("AI-система для автоматизации создания контента")

    authenticator, config = get_authenticator()

    tab_login, tab_register = st.tabs(["Вход", "Регистрация"])

    with tab_login:
        try:
            authenticator.login(location="unrendered")
        except Exception as e:
            st.error(f"Ошибка входа: {e}")

        if st.session_state.get("authentication_status") is False:
            st.error("Неверный логин или пароль")
        elif st.session_state.get("authentication_status") is None:
            st.info("Введите логин и пароль для входа")

        with st.form("login_form"):
            username = st.text_input("Логин")
            password = st.text_input("Пароль", type="password")
            submitted = st.form_submit_button("Войти", use_container_width=True)

        if submitted:
            try:
                authenticator2, config2 = get_authenticator()
                name, auth_status, uname = authenticator2.login(
                    location="unrendered",
                )
                if auth_status:
                    st.session_state["authentication_status"] = True
                    st.session_state["name"] = name
                    st.session_state["username"] = uname
                    st.rerun()
                else:
                    st.error("Неверный логин или пароль")
            except Exception as e:
                st.error(f"Ошибка: {e}")

    with tab_register:
        st.subheader("Создать аккаунт")
        try:
            (
                email_registered,
                username_registered,
                name_registered,
            ) = authenticator.register_user(location="unrendered", pre_authorization=False)
            if email_registered:
                save_config(config)
                st.success(f"Пользователь {name_registered} успешно зарегистрирован!")
                st.info("Теперь войдите через вкладку «Вход»")
        except Exception as e:
            st.error(f"Ошибка регистрации: {e}")

    return authenticator, config
