import streamlit as st
from utils.sheets import get_user_history, clear_user_history


def render(username: str):
    st.title("📋 История генераций")
    st.markdown(
        "<p style='color:#94A3B8;margin-top:-8px;'>Все ваши прошлые проекты и генерации в одном месте.</p>",
        unsafe_allow_html=True,
    )
    st.markdown("---")

    history = get_user_history(username)

    if not history:
        st.markdown("""
        <div class="pg-card" style="text-align:center; padding:40px;">
            <div style="font-size:3rem;">📭</div>
            <h3 style="color:#A78BFA;">История пуста</h3>
            <p style="color:#64748B;">Начните создавать контент — ваши генерации появятся здесь</p>
        </div>
        """, unsafe_allow_html=True)
        return

    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown(
            f"<p style='color:#94A3B8;'>Найдено записей: "
            f"<span style='color:#A78BFA;font-weight:700;'>{len(history)}</span></p>",
            unsafe_allow_html=True,
        )
    with col2:
        if st.button("🗑️ Очистить историю", type="secondary", use_container_width=True):
            if clear_user_history(username):
                st.success("✅ История очищена")
                st.rerun()
            else:
                st.error("Ошибка при очистке")

    st.markdown("")

    for i, record in enumerate(reversed(history)):
        step = record.get("step", "")
        ts = record.get("timestamp", "")
        ptopic = record.get("podcast_topic", "")

        step_colors = {
            "Шаг 1": "#8B5CF6",
            "Шаг 2": "#EC4899",
            "Шаг 3": "#F97316",
            "Шаг 4": "#10B981",
            "Шаг 5": "#3B82F6",
        }
        color = next((v for k, v in step_colors.items() if k in step), "#64748B")

        label = f"[{ts}] {step} — {ptopic}" if ptopic else f"[{ts}] {step}"
        with st.expander(label, expanded=(i == 0)):
            st.markdown('<div class="result-block">', unsafe_allow_html=True)
            st.markdown(record.get("result", ""))
            st.markdown("</div>", unsafe_allow_html=True)
