import streamlit as st
from core.ideas import generate_ideas
from utils.sheets import save_generation
from utils.zapier import send_ideas_to_zapier


def _char_word_counter(text: str) -> str:
    words = len(text.split()) if text.strip() else 0
    chars = len(text)
    return f"<div style='text-align:right;font-size:.72rem;color:#64748B;margin-top:2px;'>{words} сл. · {chars} симв.</div>"


def render(username: str):
    # ── Шапка шага ──────────────────────────────────────────────
    from app import render_step_road
    st.markdown('<div class="step-badge">Шаг 1 из 5</div>', unsafe_allow_html=True)
    st.title("🎯 Идеи выпусков")
    st.markdown(
        "<p style='color:#94A3B8;margin-top:-8px;'>Давайте создадим эпизоды, о которых будут говорить! "
        "Расскажите о своём шоу, и ИИ предложит крутые темы.</p>",
        unsafe_allow_html=True,
    )
    render_step_road(1)

    # ── Форма ────────────────────────────────────────────────────
    with st.form("ideas_form"):
        st.markdown('<div class="pg-card">', unsafe_allow_html=True)
        st.markdown("#### 🎙️ О вашем шоу")
        col1, col2 = st.columns(2)

        with col1:
            topic = st.text_input(
                "🎯 Тематика подкаста *",
                placeholder="Например: бизнес и стартапы в России",
                value=st.session_state.get("podcast_topic", ""),
            )
            audience = st.text_area(
                "👥 Ваша аудитория *",
                placeholder="Расскажите о своих слушателях — это будет супер!\nНапример: предприниматели 25–40 лет, интересуются инвестициями",
                value=st.session_state.get("podcast_audience", ""),
                height=100,
            )
            st.markdown(_char_word_counter(st.session_state.get("podcast_audience", "")), unsafe_allow_html=True)

            expertise = st.text_area(
                "🏆 Ваша экспертиза",
                placeholder="Что вы знаете лучше других?\nНапример: 7 лет в венчурном инвестировании, 3 собственных стартапа",
                value=st.session_state.get("podcast_expertise", ""),
                height=90,
            )

        with col2:
            format_ = st.selectbox(
                "🎬 Формат выпусков",
                ["Интервью с экспертом", "Монолог ведущего", "Дискуссия", "Кейс-разбор", "Q&A", "Обзор"],
                index=["Интервью с экспертом", "Монолог ведущего", "Дискуссия", "Кейс-разбор", "Q&A", "Обзор"].index(
                    st.session_state.get("podcast_format", "Интервью с экспертом")
                ),
            )
            frequency = st.selectbox(
                "📆 Частота публикаций",
                ["Еженедельно", "2 раза в неделю", "2 раза в месяц", "Ежемесячно"],
                index=["Еженедельно", "2 раза в неделю", "2 раза в месяц", "Ежемесячно"].index(
                    st.session_state.get("podcast_frequency", "Еженедельно")
                ),
            )
            examples = st.text_area(
                "💡 Вдохновляющие подкасты в вашей нише",
                placeholder="Что слушаете сами?\nНапример: Lex Fridman Podcast, How I Built This",
                value=st.session_state.get("podcast_examples", ""),
                height=90,
            )
            count = st.slider("✨ Сколько идей придумать", min_value=5, max_value=20, value=10)

        st.markdown("</div>", unsafe_allow_html=True)

        submitted = st.form_submit_button(
            "✨ Сгенерировать идеи — дайте ИИ немного магии!",
            use_container_width=True,
            type="primary",
        )

    # ── Генерация ────────────────────────────────────────────────
    if submitted:
        if not topic or not audience:
            st.warning("⚠️ Заполните тематику и описание аудитории")
            return

        st.session_state.update({
            "podcast_topic": topic,
            "podcast_audience": audience,
            "podcast_format": format_,
            "podcast_frequency": frequency,
            "podcast_expertise": expertise,
            "podcast_examples": examples,
        })

        st.markdown("---")
        st.markdown("#### ✨ Результат")
        with st.status("🔄 Придумываю крутые идеи для вашего шоу...", expanded=True) as status:
            result = generate_ideas(topic, audience, format_, frequency, count, expertise, examples)
            if result:
                status.update(label="🎉 Идеи готовы!", state="complete")

        if result:
            st.session_state["step1_result"] = result
            save_generation(username, "Шаг 1 — Идеи", topic, result)
            send_ideas_to_zapier(username, topic, result)
            st.success("✅ Идеально! Идеи сохранены. Переходите к Шагу 2 — Контент-план.")

    # ── Показ результата ─────────────────────────────────────────
    if st.session_state.get("step1_result"):
        st.markdown("---")

        tab_view, tab_edit = st.tabs(["👁️ Просмотр", "✏️ Редактирование"])

        with tab_view:
            st.markdown('<div class="result-block">', unsafe_allow_html=True)
            st.markdown(st.session_state["step1_result"])
            st.markdown("</div>", unsafe_allow_html=True)
            if st.button("📋 Скопировать в буфер", key="copy_ideas"):
                st.markdown(
                    f"<textarea id='cp1' style='position:absolute;left:-9999px'>{st.session_state['step1_result']}</textarea>"
                    "<script>document.getElementById('cp1').select();document.execCommand('copy');</script>",
                    unsafe_allow_html=True,
                )
                st.toast("Скопировано!", icon="📋")

        with tab_edit:
            st.info("💡 Совет: отредактируй текст как хочешь — результат сохранится")
            edited = st.text_area(
                "Редактируй идеи",
                value=st.session_state["step1_result"],
                height=400,
                key="ideas_editor",
            )
            st.markdown(_char_word_counter(edited), unsafe_allow_html=True)
            if st.button("💾 Сохранить изменения", key="save_ideas"):
                st.session_state["step1_result"] = edited
                st.success("✅ Изменения сохранены")
                st.rerun()
