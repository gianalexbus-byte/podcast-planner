import json
import streamlit as st


def render(username: str):
    st.title("📡 Логи Zapier")
    st.markdown(
        "<p style='color:#94A3B8;margin-top:-8px;'>Все webhook-события, отправленные в Zapier.</p>",
        unsafe_allow_html=True,
    )
    st.markdown("---")

    try:
        with open("zapier_events.log", "r", encoding="utf-8") as f:
            lines = [l.strip() for l in f.readlines() if l.strip()]
    except FileNotFoundError:
        st.info("📭 Событий Zapier ещё нет — файл логов будет создан после первой генерации.")
        return

    if not lines:
        st.info("📭 Событий Zapier ещё нет.")
        return

    total = len(lines)
    ok = sum(1 for l in lines if json.loads(l).get("success"))
    fail = total - ok

    c1, c2, c3 = st.columns(3)
    c1.metric("📊 Всего событий", total)
    c2.metric("✅ Успешных", ok)
    c3.metric("❌ Ошибок", fail)

    st.markdown("---")
    st.markdown("#### Последние 50 событий")

    for line in reversed(lines[-50:]):
        try:
            ev = json.loads(line)
            icon = "✅" if ev.get("success") else "❌"
            color = "#10B981" if ev.get("success") else "#EF4444"
            st.markdown(
                f"<div style='background:rgba(30,33,58,.6);border:1px solid rgba(139,92,246,.15);"
                f"border-left:3px solid {color};border-radius:8px;padding:8px 14px;margin-bottom:6px;"
                f"font-size:.85rem;'>"
                f"{icon} <span style='color:#94A3B8;'>{ev.get('timestamp','')}</span>"
                f" — <span style='color:#C4B5FD;font-weight:600;'>{ev.get('event','')}</span>"
                f"</div>",
                unsafe_allow_html=True,
            )
        except Exception:
            continue

    st.markdown("---")
    if st.button("🗑️ Очистить логи", type="secondary"):
        try:
            open("zapier_events.log", "w").close()
            st.success("✅ Логи очищены")
            st.rerun()
        except Exception as e:
            st.error(f"Ошибка: {e}")
