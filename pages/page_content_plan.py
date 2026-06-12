import re
import requests
import streamlit as st
from core.content_plan import generate_content_plan
from utils.sheets import save_generation, save_content_plan
from utils.zapier import send_content_plan_to_zapier
from config.settings import N8N_WEBHOOK_URL


def _parse_idea_titles(raw: str) -> list[str]:
    titles = re.findall(r"##\s+Идея\s+№?\d+[:\.]?\s*(.+)", raw)
    if titles:
        return [t.strip() for t in titles]
    lines = [l.strip() for l in raw.splitlines() if l.strip().startswith("##")]
    return [l.lstrip("#").strip() for l in lines] if lines else []


def _filter_ideas_by_titles(raw: str, titles: list[str]) -> str:
    blocks = re.split(r"(?=##\s+Идея)", raw)
    result_blocks = []
    for block in blocks:
        for title in titles:
            if title.lower() in block.lower():
                result_blocks.append(block.strip())
                break
    return "\n\n".join(result_blocks) if result_blocks else raw


def render(username: str):
    from app import render_step_road

    if not st.session_state.get("step1_result"):
        st.warning("⚠️ Сначала завершите Шаг 1 — сгенерируйте идеи выпусков.")
        return

    st.markdown('<div class="step-badge">Шаг 2 из 5</div>', unsafe_allow_html=True)
    st.title("📅 Контент-план")
    st.markdown(
        "<p style='color:#94A3B8;margin-top:-8px;'>Выберите лучшие идеи и создайте "
        "расписание публикаций — ваш личный редакционный план!</p>",
        unsafe_allow_html=True,
    )
    render_step_road(2)

    topic = st.session_state.get("podcast_topic", "")
    audience = st.session_state.get("podcast_audience", "")
    frequency = st.session_state.get("podcast_frequency", "Еженедельно")
    raw_ideas = st.session_state.get("step1_result", "")

    # ── Выбор идей ───────────────────────────────────────────────
    idea_titles = _parse_idea_titles(raw_ideas)

    st.markdown('<div class="pg-card">', unsafe_allow_html=True)
    st.markdown("#### 🎯 Выберите идеи для контент-плана")
    st.markdown("<p style='color:#94A3B8;font-size:.85rem;'>Отметьте темы, которые войдут в расписание</p>",
                unsafe_allow_html=True)

    selected_titles: list[str] = []
    if idea_titles:
        prev_selected = st.session_state.get("selected_idea_titles", idea_titles)
        cols = st.columns(2)
        for i, title in enumerate(idea_titles):
            with cols[i % 2]:
                checked = st.checkbox(title, value=(title in prev_selected), key=f"idea_cb_{i}")
                if checked:
                    selected_titles.append(title)

        if not selected_titles:
            st.warning("⚠️ Выберите хотя бы одну идею")

        st.session_state["selected_idea_titles"] = selected_titles
        selected_ideas_text = _filter_ideas_by_titles(raw_ideas, selected_titles) if selected_titles else raw_ideas
    else:
        st.info("💡 Идеи загружены как текст — можно отредактировать ниже")
        selected_ideas_text = raw_ideas

    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("")

    # ── Форма ────────────────────────────────────────────────────
    with st.form("content_plan_form"):
        st.markdown('<div class="pg-card">', unsafe_allow_html=True)
        st.markdown("#### ⚙️ Параметры планирования")

        ideas_input = st.text_area(
            "📋 Идеи для планирования (можно отредактировать)",
            value=selected_ideas_text,
            height=150,
        )
        col1, col2 = st.columns(2)
        with col1:
            period = st.selectbox(
                "📆 Период планирования",
                ["1 месяц", "2 месяца", "3 месяца", "6 месяцев"],
                index=["1 месяц", "2 месяца", "3 месяца", "6 месяцев"].index(
                    st.session_state.get("content_period", "1 месяц")
                ),
            )
        with col2:
            st.text_input("🔁 Частота публикаций", value=frequency, disabled=True)

        st.markdown("</div>", unsafe_allow_html=True)

        submitted = st.form_submit_button(
            "📅 Сформировать контент-план",
            use_container_width=True,
            type="primary",
        )

    if submitted:
        if not ideas_input.strip():
            st.error("⚠️ Нет идей для планирования")
            return

        st.session_state["content_period"] = period

        st.markdown("---")
        st.markdown("#### ✨ Результат")
        with st.status("🔄 Формирую ваш редакционный план...", expanded=True) as status:
            result = generate_content_plan(topic, audience, period, frequency, ideas_input)
            if result:
                status.update(label="🎉 Контент-план готов!", state="complete")

        if result:
            st.session_state["step2_result"] = result
            save_generation(username, "Шаг 2 — Контент-план", topic, result)
            save_content_plan(username, topic, period, result)
            send_content_plan_to_zapier(username, topic, period, result)

            if N8N_WEBHOOK_URL and not N8N_WEBHOOK_URL.startswith("https://your-"):
                try:
                    requests.post(N8N_WEBHOOK_URL, json={
                        "username": username,
                        "podcast_topic": topic,
                        "period": period,
                        "event": "content_plan_created",
                    }, timeout=5)
                except Exception:
                    pass

            st.success("✅ Контент-план сохранён! Переходите к Шагу 3 — Структура эпизода.")

    # ── Результат ─────────────────────────────────────────────────
    if st.session_state.get("step2_result"):
        st.markdown("---")

        tab_view, tab_edit = st.tabs(["👁️ Просмотр", "✏️ Редактирование"])

        with tab_view:
            st.markdown('<div class="result-block">', unsafe_allow_html=True)
            st.markdown(st.session_state["step2_result"])
            st.markdown("</div>", unsafe_allow_html=True)

        with tab_edit:
            st.info("💡 Совет: отредактируй план под свои нужды")
            edited = st.text_area(
                "Редактируй контент-план",
                value=st.session_state["step2_result"],
                height=400,
                key="cp_editor",
            )
            words = len(edited.split()) if edited.strip() else 0
            st.markdown(
                f"<div style='text-align:right;font-size:.72rem;color:#64748B;'>{words} сл. · {len(edited)} симв.</div>",
                unsafe_allow_html=True,
            )
            if st.button("💾 Сохранить изменения", key="save_cp"):
                st.session_state["step2_result"] = edited
                st.success("✅ Изменения сохранены")
                st.rerun()
