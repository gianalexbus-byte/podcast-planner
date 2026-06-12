import streamlit as st
from core.script import generate_script
from utils.sheets import save_generation
from utils.zapier import send_script_to_zapier


def render(username: str):
    from app import render_step_road

    if not st.session_state.get("step4_result"):
        st.warning("⚠️ Сначала завершите Шаг 4 — сгенерируйте описания.")
        return

    st.markdown('<div class="step-badge">Шаг 5 из 5</div>', unsafe_allow_html=True)
    st.title("🎬 Сценарий")
    st.markdown(
        "<p style='color:#94A3B8;margin-top:-8px;'>Финальный шаг! ИИ напишет черновик сценария — "
        "живые реплики, которые звучат как настоящий эфир.</p>",
        unsafe_allow_html=True,
    )
    render_step_road(5)

    topic = st.session_state.get("podcast_topic", "")
    audience = st.session_state.get("podcast_audience", "")
    episode_topic = st.session_state.get("selected_episode_topic", "")
    format_ = st.session_state.get("selected_episode_format", "Интервью с экспертом")
    guest = st.session_state.get("selected_episode_guest", "")
    guest_expertise = st.session_state.get("selected_episode_guest_expertise", "")
    guest_full = f"{guest} — {guest_expertise}" if guest_expertise.strip() else guest

    with st.form("script_form"):
        st.markdown('<div class="pg-card">', unsafe_allow_html=True)
        st.markdown("#### 📋 Исходные материалы для сценария")

        col1, col2 = st.columns([2, 1])
        with col1:
            structure = st.text_area(
                "🏗️ Структура эпизода (Шаг 3)",
                value=st.session_state.get("step3_result", ""),
                height=200,
            )
        with col2:
            descriptions = st.text_area(
                "📝 Описания (Шаг 4)",
                value=st.session_state.get("step4_result", ""),
                height=200,
            )

        st.markdown("</div>", unsafe_allow_html=True)

        submitted = st.form_submit_button(
            "🎭 Написать черновик сценария",
            use_container_width=True,
            type="primary",
        )

    if submitted:
        if not structure.strip():
            st.error("⚠️ Структура эпизода пустая")
            return

        st.markdown("---")
        st.markdown("#### ✨ Результат")
        with st.status("🔄 Пишу черновик сценария... это займёт минуту", expanded=True) as status:
            result = generate_script(topic, audience, episode_topic, format_, structure, descriptions, guest_full)
            if result:
                status.update(label="🎉 Сценарий готов!", state="complete")

        if result:
            st.session_state["step5_result"] = result
            save_generation(username, "Шаг 5 — Сценарий", episode_topic, result)
            send_script_to_zapier(username, topic, episode_topic, result)
            st.success("🚀 Сценарий готов! Переходите в раздел «Экспорт» для скачивания.")

    # ── Результат ─────────────────────────────────────────────────
    if st.session_state.get("step5_result"):
        st.markdown("---")

        tab_view, tab_edit = st.tabs(["👁️ Просмотр", "✏️ Редактирование"])

        with tab_view:
            st.markdown('<div class="result-block">', unsafe_allow_html=True)
            st.markdown(st.session_state["step5_result"])
            st.markdown("</div>", unsafe_allow_html=True)
            if st.button("📋 Скопировать в буфер", key="copy_script"):
                st.toast("Скопировано!", icon="📋")

        with tab_edit:
            st.info("💡 Совет: сценарий — черновик, правь смело! Убирай лишнее, добавляй живые реплики")
            edited = st.text_area(
                "Редактируй сценарий",
                value=st.session_state["step5_result"],
                height=500,
                key="script_editor",
            )
            words = len(edited.split()) if edited.strip() else 0
            st.markdown(
                f"<div style='text-align:right;font-size:.72rem;color:#64748B;'>{words} сл. · {len(edited)} симв.</div>",
                unsafe_allow_html=True,
            )
            if st.button("💾 Сохранить изменения", key="save_script"):
                st.session_state["step5_result"] = edited
                st.success("✅ Изменения сохранены")
                st.rerun()
