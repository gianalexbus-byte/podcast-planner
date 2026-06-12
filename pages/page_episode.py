import streamlit as st
from core.episode import generate_episode_structure
from utils.sheets import save_generation
from utils.zapier import send_episode_to_zapier


def render(username: str):
    from app import render_step_road

    if not st.session_state.get("step2_result"):
        st.warning("⚠️ Сначала завершите Шаг 2 — сформируйте контент-план.")
        return

    st.markdown('<div class="step-badge">Шаг 3 из 5</div>', unsafe_allow_html=True)
    st.title("🎙️ Структура эпизода")
    st.markdown(
        "<p style='color:#94A3B8;margin-top:-8px;'>Давайте создадим эпизод, который запомнят слушатели! "
        "Укажите тему, и ИИ выстроит идеальную структуру.</p>",
        unsafe_allow_html=True,
    )
    render_step_road(3)

    topic = st.session_state.get("podcast_topic", "")
    audience = st.session_state.get("podcast_audience", "")

    with st.form("episode_form"):
        st.markdown('<div class="pg-card">', unsafe_allow_html=True)
        st.markdown("#### 🎙️ Параметры эпизода")

        episode_topic = st.text_input(
            "🎯 Тема эпизода *",
            placeholder="Например: Как привлечь первые инвестиции без трекшена",
            value=st.session_state.get("selected_episode_topic", ""),
        )

        col1, col2 = st.columns(2)
        with col1:
            format_ = st.selectbox(
                "🎬 Формат эпизода",
                ["Интервью с экспертом", "Монолог ведущего", "Дискуссия", "Кейс-разбор", "Q&A", "Обзор"],
                index=["Интервью с экспертом", "Монолог ведущего", "Дискуссия", "Кейс-разбор", "Q&A", "Обзор"].index(
                    st.session_state.get("selected_episode_format", "Интервью с экспертом")
                ),
            )
            duration = st.slider(
                "⏱️ Ожидаемая длительность (минут)",
                min_value=15, max_value=120,
                value=st.session_state.get("selected_episode_duration", 45),
                step=5,
            )
        with col2:
            guest = st.text_input(
                "👤 Имя и должность гостя",
                placeholder="Алексей Иванов, партнёр фонда XYZ",
                value=st.session_state.get("selected_episode_guest", ""),
            )
            if format_ == "Интервью с экспертом":
                guest_expertise = st.text_area(
                    "🏆 Экспертиза и бэкграунд гостя",
                    placeholder="15 лет в венчурном рынке, инвестировал в 40+ стартапов...",
                    value=st.session_state.get("selected_episode_guest_expertise", ""),
                    height=100,
                )
            else:
                guest_expertise = ""

        st.markdown("</div>", unsafe_allow_html=True)

        submitted = st.form_submit_button(
            "🏗️ Создать структуру эпизода",
            use_container_width=True,
            type="primary",
        )

    if submitted:
        if not episode_topic.strip():
            st.error("⚠️ Введите тему эпизода")
            return

        st.session_state.update({
            "selected_episode_topic": episode_topic,
            "selected_episode_format": format_,
            "selected_episode_guest": guest,
            "selected_episode_guest_expertise": guest_expertise,
            "selected_episode_duration": duration,
        })

        guest_full = f"{guest} — {guest_expertise}" if guest_expertise.strip() else guest

        st.markdown("---")
        st.markdown("#### ✨ Результат")
        with st.status("🔄 Выстраиваю идеальную структуру эпизода...", expanded=True) as status:
            result = generate_episode_structure(topic, audience, episode_topic, format_, guest_full, duration)
            if result:
                status.update(label="🎉 Структура готова!", state="complete")

        if result:
            st.session_state["step3_result"] = result
            save_generation(username, "Шаг 3 — Структура эпизода", episode_topic, result)
            send_episode_to_zapier(username, topic, episode_topic, result)
            st.success("✅ Структура готова! Переходите к Шагу 4 — Описания.")

    # ── Результат ─────────────────────────────────────────────────
    if st.session_state.get("step3_result"):
        st.markdown("---")

        tab_view, tab_edit = st.tabs(["👁️ Просмотр", "✏️ Редактирование"])

        with tab_view:
            st.markdown('<div class="result-block">', unsafe_allow_html=True)
            st.markdown(st.session_state["step3_result"])
            st.markdown("</div>", unsafe_allow_html=True)

        with tab_edit:
            st.info("💡 Совет: скорректируй структуру — добавь или убери блоки")
            edited = st.text_area(
                "Редактируй структуру",
                value=st.session_state["step3_result"],
                height=450,
                key="episode_editor",
            )
            words = len(edited.split()) if edited.strip() else 0
            st.markdown(
                f"<div style='text-align:right;font-size:.72rem;color:#64748B;'>{words} сл. · {len(edited)} симв.</div>",
                unsafe_allow_html=True,
            )
            if st.button("💾 Сохранить изменения", key="save_episode"):
                st.session_state["step3_result"] = edited
                st.success("✅ Изменения сохранены")
                st.rerun()
