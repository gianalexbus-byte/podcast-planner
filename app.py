import streamlit as st

st.set_page_config(
    page_title="Podcast Producer AI",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

GRADIENT = "linear-gradient(135deg, #8B5CF6, #EC4899, #F97316)"
GRADIENT_BTN = "linear-gradient(135deg, #8B5CF6 0%, #EC4899 50%, #F97316 100%)"

st.markdown(f"""
<style>
  /* ── Base ── */
  html, body, [data-testid="stAppViewContainer"] {{
      background: #0F172A;
      color: #F1F5F9;
  }}
  [data-testid="stMain"] {{ background: #0F172A; }}

  /* ── Sidebar ── */
  [data-testid="stSidebar"] {{
      background: #0D1224 !important;
      border-right: 1px solid rgba(139,92,246,.25);
  }}
  [data-testid="stSidebar"] * {{ color: #CBD5E1; }}

  /* Скрываем автоматическое multipage-меню Streamlit */
  [data-testid="stSidebarNav"] {{ display: none !important; }}

  /* ── Typography ── */
  h1 {{ background: {GRADIENT}; -webkit-background-clip: text;
        -webkit-text-fill-color: transparent; background-clip: text;
        font-size: 2rem !important; font-weight: 800 !important; }}
  h2 {{ color: #A78BFA !important; font-weight: 700 !important; }}
  h3 {{ color: #C4B5FD !important; }}
  p, label, div {{ color: #CBD5E1; }}

  /* ── Cards ── */
  .pg-card {{
      background: rgba(30,33,58,.7);
      border: 1px solid rgba(139,92,246,.2);
      border-radius: 14px;
      padding: 20px 24px;
      margin-bottom: 16px;
      backdrop-filter: blur(10px);
      transition: transform .25s, box-shadow .25s, border-color .25s;
  }}
  .pg-card:hover {{
      transform: translateY(-2px);
      box-shadow: 0 8px 32px rgba(139,92,246,.2);
      border-color: rgba(139,92,246,.5);
  }}
  .pg-card-done {{
      border-left: 4px solid #10B981;
  }}
  .pg-card-active {{
      border-left: 4px solid #8B5CF6;
  }}
  .pg-card-idle {{
      border-left: 4px solid #334155;
  }}

  /* ── Step badge ── */
  .step-badge {{
      display:inline-block;
      background: {GRADIENT};
      color:#fff !important;
      font-size:.7rem;
      font-weight:700;
      padding:2px 10px;
      border-radius:20px;
      margin-bottom:6px;
  }}

  /* ── Gradient buttons ── */
  div.stButton > button[kind="primary"],
  div.stFormSubmitButton > button[kind="primary"] {{
      background: {GRADIENT_BTN} !important;
      color: #fff !important;
      border: none !important;
      border-radius: 10px !important;
      font-size: 15px !important;
      font-weight: 600 !important;
      padding: 10px 24px !important;
      transition: opacity .2s, transform .2s, box-shadow .2s !important;
      box-shadow: 0 4px 20px rgba(139,92,246,.3) !important;
  }}
  div.stButton > button[kind="primary"]:hover,
  div.stFormSubmitButton > button[kind="primary"]:hover {{
      opacity: .9;
      transform: translateY(-2px);
      box-shadow: 0 8px 30px rgba(139,92,246,.45) !important;
  }}

  /* Secondary buttons */
  div.stButton > button[kind="secondary"] {{
      background: rgba(139,92,246,.1) !important;
      color: #A78BFA !important;
      border: 1px solid rgba(139,92,246,.35) !important;
      border-radius: 10px !important;
      transition: background .2s, transform .2s;
  }}
  div.stButton > button[kind="secondary"]:hover {{
      background: rgba(139,92,246,.22) !important;
      transform: translateY(-1px);
  }}

  /* ── Inputs ── */
  [data-testid="stTextInput"] input,
  [data-testid="stTextArea"] textarea,
  [data-testid="stSelectbox"] > div {{
      background: #1E2235 !important;
      border: 1px solid rgba(139,92,246,.25) !important;
      border-radius: 10px !important;
      color: #F1F5F9 !important;
  }}
  [data-testid="stTextInput"] input:focus,
  [data-testid="stTextArea"] textarea:focus {{
      border-color: #8B5CF6 !important;
      box-shadow: 0 0 0 2px rgba(139,92,246,.2) !important;
  }}

  /* ── Tabs ── */
  [data-testid="stTabs"] [data-baseweb="tab-list"] {{
      background: #1E2235;
      border-radius: 10px;
      gap: 4px;
      padding: 4px;
  }}
  [data-testid="stTabs"] [data-baseweb="tab"] {{
      border-radius: 8px !important;
      color: #94A3B8 !important;
      font-weight: 600;
  }}
  [data-testid="stTabs"] [aria-selected="true"] {{
      background: {GRADIENT_BTN} !important;
      color: #fff !important;
  }}

  /* ── Progress bar ── */
  [data-testid="stProgress"] > div > div {{
      background: {GRADIENT_BTN} !important;
  }}

  /* ── Metric cards ── */
  [data-testid="metric-container"] {{
      background: rgba(30,33,58,.8) !important;
      border: 1px solid rgba(139,92,246,.2) !important;
      border-radius: 12px !important;
      padding: 12px !important;
  }}

  /* ── Radio nav ── */
  div[data-testid="stRadio"] > div {{ gap: 4px; }}
  div[data-testid="stRadio"] label {{
      background: rgba(30,33,58,.6);
      border: 1px solid rgba(139,92,246,.15);
      border-radius: 8px;
      padding: 7px 12px;
      transition: background .2s, border-color .2s;
      width: 100%;
  }}
  div[data-testid="stRadio"] label:hover {{
      background: rgba(139,92,246,.15);
      border-color: rgba(139,92,246,.4);
  }}

  /* ── Alerts ── */
  [data-testid="stAlert"] {{
      border-radius: 10px !important;
      border-left-width: 4px !important;
  }}

  /* ── Expander ── */
  [data-testid="stExpander"] {{
      background: rgba(30,33,58,.6) !important;
      border: 1px solid rgba(139,92,246,.2) !important;
      border-radius: 10px !important;
  }}

  /* ── Divider ── */
  hr {{ border-color: rgba(139,92,246,.2) !important; }}

  /* ── Checkbox ── */
  [data-testid="stCheckbox"] label {{ color: #CBD5E1 !important; }}

  /* ── Slider ── */
  [data-testid="stSlider"] > div > div > div {{
      background: {GRADIENT_BTN} !important;
  }}

  /* ── Scrollbar ── */
  ::-webkit-scrollbar {{ width: 5px; }}
  ::-webkit-scrollbar-thumb {{
      background: rgba(139,92,246,.4);
      border-radius: 3px;
  }}

  /* ── Result block ── */
  .result-block {{
      background: rgba(20,24,40,.8);
      border: 1px solid rgba(139,92,246,.2);
      border-left: 4px solid #8B5CF6;
      border-radius: 12px;
      padding: 20px 24px;
      backdrop-filter: blur(8px);
      animation: fadeIn .4s ease;
  }}
  @keyframes fadeIn {{
      from {{ opacity:0; transform:translateY(8px); }}
      to   {{ opacity:1; transform:translateY(0); }}
  }}

  /* ── Progress road ── */
  .road-wrap {{
      display:flex; align-items:center; gap:0;
      margin: 12px 0 20px;
  }}
  .road-step {{
      flex:1; text-align:center; font-size:.7rem; font-weight:700;
      padding: 7px 4px;
      border-radius: 8px;
      position: relative;
  }}
  .road-step.done {{ background: rgba(16,185,129,.18); color:#10B981; border:1px solid rgba(16,185,129,.4); }}
  .road-step.active {{
      background: {GRADIENT_BTN};
      color:#fff;
      box-shadow: 0 4px 16px rgba(139,92,246,.4);
  }}
  .road-step.idle {{ background: rgba(30,33,58,.6); color:#475569; border:1px solid rgba(51,65,85,.5); }}
  .road-sep {{ width:16px; height:2px; background: rgba(139,92,246,.25); }}
  .road-sep.done {{ background: rgba(16,185,129,.5); }}
</style>
""", unsafe_allow_html=True)

import yaml
import importlib
import streamlit_authenticator as stauth
from yaml.loader import SafeLoader
from config.settings import CREDENTIALS_FILE


def load_config() -> dict:
    with open(CREDENTIALS_FILE) as f:
        return yaml.load(f, Loader=SafeLoader)


def save_config(config: dict) -> None:
    with open(CREDENTIALS_FILE, "w") as f:
        yaml.dump(config, f, default_flow_style=False, allow_unicode=True)


def get_authenticator(config: dict) -> stauth.Authenticate:
    return stauth.Authenticate(
        config["credentials"],
        config["cookie"]["name"],
        config["cookie"]["key"],
        config["cookie"]["expiry_days"],
        auto_hash=True,
    )


PAGES = [
    ("ideas",        "🎯", "Идеи выпусков",      "step1_result"),
    ("content_plan", "📅", "Контент-план",        "step2_result"),
    ("episode",      "🎙️", "Структура эпизода",  "step3_result"),
    ("descriptions", "📝", "Описания",            "step4_result"),
    ("script",       "🎬", "Сценарий",            "step5_result"),
    ("history",      "📋", "История",             None),
    ("export",       "⬇️", "Экспорт",            None),
    ("zapier_logs",  "📡", "Логи Zapier",         None),
]


def render_sidebar(authenticator: stauth.Authenticate) -> str:
    name = st.session_state.get("name", "")
    steps_done = sum(1 for _, _, _, k in PAGES[:5] if k and st.session_state.get(k))

    with st.sidebar:
        st.markdown("""
        <div style="text-align:center; padding:16px 0 8px;">
            <div style="font-size:2.2rem;">🎙️</div>
            <div style="background:linear-gradient(135deg,#8B5CF6,#EC4899,#F97316);
                        -webkit-background-clip:text; -webkit-text-fill-color:transparent;
                        font-size:1rem; font-weight:800; letter-spacing:.5px;">
                Podcast Producer AI
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div style="text-align:center; margin-bottom:8px;">
            <span style="background:rgba(139,92,246,.15); border:1px solid rgba(139,92,246,.3);
                         border-radius:20px; padding:3px 14px; font-size:.8rem; color:#A78BFA;">
                👤 {name}
            </span>
        </div>
        """, unsafe_allow_html=True)

        authenticator.logout(button_name="Выйти", location="sidebar")
        st.markdown("---")

        st.progress(steps_done / 5, text=f"✨ Прогресс: {steps_done}/5 шагов")
        st.markdown("")

        topic = st.session_state.get("podcast_topic", "—")
        if topic != "—" and len(topic) > 16:
            topic = topic[:16] + "…"
        c1, c2 = st.columns(2)
        c1.metric("🎙️ Подкаст", topic)
        c2.metric("🚀 Шагов", f"{steps_done}/5")
        st.markdown("")

        options = [p[0] for p in PAGES]

        def fmt(key: str) -> str:
            for k, icon, label, result_key in PAGES:
                if k == key:
                    done = "✅ " if result_key and st.session_state.get(result_key) else ""
                    return f"{done}{icon} {label}"
            return key

        page = st.radio("", options=options, format_func=fmt, label_visibility="collapsed")

        st.markdown("---")
        if st.button("🔄 Новый проект", use_container_width=True, type="secondary"):
            clear_keys = [
                "step1_result", "step2_result", "step3_result", "step4_result", "step5_result",
                "podcast_topic", "podcast_audience", "podcast_format", "podcast_frequency",
                "podcast_expertise", "podcast_examples", "content_period",
                "selected_episode_topic", "selected_episode_format", "selected_episode_guest",
                "selected_episode_guest_expertise", "selected_episode_duration",
                "selected_idea_titles",
            ]
            for k in clear_keys:
                st.session_state.pop(k, None)
            st.rerun()

    return page


def render_auth_page(config: dict, authenticator: stauth.Authenticate) -> None:
    _, col, _ = st.columns([1, 2, 1])
    with col:
        st.markdown("""
        <div style="text-align:center; padding: 40px 0 20px;">
            <div style="font-size:3.5rem; margin-bottom:8px;">🎙️</div>
            <h1 style="margin:0; padding:0;">Создавай контент<br>как продюсер</h1>
            <p style="color:#94A3B8; font-size:1rem; margin-top:10px;">
                ИИ-генерация идей, планов и сценариев за минуты
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div style="display:flex; gap:12px; justify-content:center; margin: 16px 0 24px; flex-wrap:wrap;">
            <div style="background:rgba(139,92,246,.12); border:1px solid rgba(139,92,246,.3);
                        border-radius:20px; padding:6px 16px; font-size:.8rem; color:#A78BFA;">
                ✨ GPT-4o
            </div>
            <div style="background:rgba(236,72,153,.12); border:1px solid rgba(236,72,153,.3);
                        border-radius:20px; padding:6px 16px; font-size:.8rem; color:#F472B6;">
                🚀 5 шагов
            </div>
            <div style="background:rgba(249,115,22,.12); border:1px solid rgba(249,115,22,.3);
                        border-radius:20px; padding:6px 16px; font-size:.8rem; color:#FB923C;">
                📄 PDF + DOCX
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        if "auth_mode" not in st.session_state:
            st.session_state["auth_mode"] = "login"

        btn1, btn2 = st.columns(2)
        with btn1:
            if st.button("🔐 Вход", use_container_width=True,
                         type="primary" if st.session_state["auth_mode"] == "login" else "secondary"):
                st.session_state["auth_mode"] = "login"
                st.rerun()
        with btn2:
            if st.button("✍️ Регистрация", use_container_width=True,
                         type="primary" if st.session_state["auth_mode"] == "register" else "secondary"):
                st.session_state["auth_mode"] = "register"
                st.rerun()

        st.markdown("")

        if st.session_state["auth_mode"] == "login":
            authenticator.login(
                location="main",
                fields={"Form name": "Вход", "Username": "Логин", "Password": "Пароль", "Login": "Войти"},
                key="login_widget",
            )
            if st.session_state.get("authentication_status") is False:
                st.error("❌ Неверный логин или пароль")
            elif st.session_state.get("authentication_status") is None:
                st.info("👋 Введите логин и пароль для входа")
        else:
            try:
                email, username, name = authenticator.register_user(
                    location="main",
                    pre_authorized=None,
                    captcha=False,
                    fields={
                        "Form name": "Регистрация",
                        "First name": "Имя",
                        "Last name": "Фамилия",
                        "Username": "Логин",
                        "Password": "Пароль",
                        "Repeat password": "Повторите пароль",
                        "Email": "Email",
                        "Register": "Зарегистрироваться",
                    },
                    key="register_widget",
                )
                if email:
                    save_config(config)
                    st.success(f"🎉 Аккаунт **{name}** создан! Нажмите «Вход».")
                    st.session_state["auth_mode"] = "login"
            except stauth.RegisterError as e:
                st.error(str(e))
            except Exception as e:
                st.error(f"Ошибка: {e}")


def render_step_road(current_step: int) -> None:
    """Визуальная дорожка прогресса шагов."""
    labels = ["🎯 Идеи", "📅 План", "🎙️ Эпизод", "📝 Описания", "🎬 Сценарий"]
    parts = []
    for i, label in enumerate(labels):
        n = i + 1
        if n < current_step:
            cls = "done"
        elif n == current_step:
            cls = "active"
        else:
            cls = "idle"
        parts.append(f'<div class="road-step {cls}">{label}</div>')
        if i < 4:
            sep_cls = "done" if n < current_step else ""
            parts.append(f'<div class="road-sep {sep_cls}"></div>')
    html = '<div class="road-wrap">' + "".join(parts) + "</div>"
    st.markdown(html, unsafe_allow_html=True)


def main() -> None:
    config = load_config()
    authenticator = get_authenticator(config)

    if st.session_state.get("authentication_status"):
        page = render_sidebar(authenticator)
        username = st.session_state.get("username", "")

        route = {
            "ideas":        "pages.page_ideas",
            "content_plan": "pages.page_content_plan",
            "episode":      "pages.page_episode",
            "descriptions": "pages.page_descriptions",
            "script":       "pages.page_script",
            "history":      "pages.page_history",
            "export":       "pages.page_export",
            "zapier_logs":  "pages.page_zapier_logs",
        }
        mod = importlib.import_module(route[page])
        mod.render(username)
    else:
        render_auth_page(config, authenticator)


if __name__ == "__main__":
    main()
