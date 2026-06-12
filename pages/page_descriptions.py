import streamlit as st
from core.descriptions import generate_descriptions
from utils.sheets import save_generation


def render(username: str):
    from app import render_step_road

    if not st.session_state.get("step3_result"):
        st.warning("⚠️ Сначала завершите Шаг 3 — создайте структуру эпизода.")
        return

    st.markdown('<div class="step-badge">Шаг 4 из 5</div>', unsafe_allow_html=True)
    st.title("📝 Описания выпуска")
    st.markdown(
        "<p style='color:#94A3B8;margin-top:-8px;'>Создадим цепляющие описания, заголовки и анонсы — "
        "чтобы ваш эпизод нашли и захотели слушать!</p>",
        unsafe_allow_html=True,
    )
    render_step_road(4)

    topic = st.session_state.get("podcast_topic", "")
    audience = st.session_state.get("podcast_audience", "")
    episode_topic = st.session_state.get("selected_episode_topic", "")

    with st.form("descriptions_form"):
        st.markdown('<div class="pg-card">', unsafe_allow_html=True)
        st.markdown("#### 🎙️ Структура эпизода для генерации описаний")

        structure = st.text_area(
            "📋 Структура эпизода (из Шага 3, можно редактировать)",
            value=st.session_state.get("step3_result", ""),
            height=200,
        )

        st.markdown("</div>", unsafe_allow_html=True)

        submitted = st.form_submit_button(
            "✍️ Сгенерировать описания",
            use_container_width=True,
            type="primary",
        )

    if submitted:
        if not structure.strip():
            st.error("⚠️ Структура эпизода пустая")
            return

        st.markdown("---")
        st.markdown("#### ✨ Результат")
        with st.status("🔄 Пишу цепляющие описания и заголовки...", expanded=True) as status:
            result = generate_descriptions(topic, audience, episode_topic, structure)
            if result:
                status.update(label="🎉 Описания готовы!", state="complete")

        if result:
            st.session_state["step4_result"] = result
            save_generation(username, "Шаг 4 — Описания", episode_topic, result)
            st.success("✅ Описания готовы. Переходите к Шагу 5 — Сценарий.")

    # ── Результат ─────────────────────────────────────────────────
    if st.session_state.get("step4_result"):
        st.markdown("---")

        tab_view, tab_edit = st.tabs(["👁️ Просмотр", "✏️ Редактирование"])

        with tab_view:
            st.markdown('<div class="result-block">', unsafe_allow_html=True)
            st.markdown(st.session_state["step4_result"])
            st.markdown("</div>", unsafe_allow_html=True)
            if st.button("📋 Скопировать в буфер", key="copy_desc"):
                st.toast("Скопировано!", icon="📋")

        with tab_edit:
            st.info("💡 Совет: отредактируй описания перед публикацией")
            edited = st.text_area(
                "Редактируй описания",
                value=st.session_state["step4_result"],
                height=400,
                key="descriptions_editor",
            )
            words = len(edited.split()) if edited.strip() else 0
            st.markdown(
                f"<div style='text-align:right;font-size:.72rem;color:#64748B;'>{words} сл. · {len(edited)} симв.</div>",
                unsafe_allow_html=True,
            )
            if st.button("💾 Сохранить изменения", key="save_descriptions"):
                st.session_state["step4_result"] = edited
                st.success("✅ Изменения сохранены")
                st.rerun()
