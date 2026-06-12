import json
import streamlit as st
from datetime import datetime
from utils.export import export_docx, export_pdf

SESSION_KEYS = [
    "podcast_topic", "podcast_audience", "podcast_format", "podcast_frequency",
    "podcast_expertise", "podcast_examples",
    "selected_episode_topic", "selected_episode_format", "selected_episode_guest",
    "selected_episode_guest_expertise", "selected_episode_duration", "content_period",
    "step1_result", "step2_result", "step3_result", "step4_result", "step5_result",
]

STEP_LABELS = {
    "ideas": ("🎯 Идеи", "step1_result"),
    "content_plan": ("📅 Контент-план", "step2_result"),
    "episode": ("🎙️ Эпизод", "step3_result"),
    "descriptions": ("📝 Описания", "step4_result"),
    "script": ("🎬 Сценарий", "step5_result"),
}


def render(username: str):
    st.title("⬇️ Экспорт результатов")
    st.markdown(
        "<p style='color:#94A3B8;margin-top:-8px;'>Скачайте всё что создали — в удобном формате.</p>",
        unsafe_allow_html=True,
    )
    st.markdown("---")

    topic = st.session_state.get("podcast_topic", "podcast")
    completed = {k: bool(st.session_state.get(v)) for k, (_, v) in STEP_LABELS.items()}

    # ── Статус шагов ─────────────────────────────────────────────
    st.markdown("#### 📊 Статус проекта")
    cols = st.columns(5)
    for i, (key, (label, _)) in enumerate(STEP_LABELS.items()):
        with cols[i]:
            if completed[key]:
                st.markdown(f"""
                <div style="background:rgba(16,185,129,.12); border:1px solid rgba(16,185,129,.35);
                            border-radius:10px; padding:10px; text-align:center;">
                    <div style="font-size:1.2rem;">✅</div>
                    <div style="font-size:.75rem; color:#10B981; font-weight:700;">{label}</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style="background:rgba(30,33,58,.5); border:1px solid rgba(51,65,85,.5);
                            border-radius:10px; padding:10px; text-align:center;">
                    <div style="font-size:1.2rem;">⬜</div>
                    <div style="font-size:.75rem; color:#475569; font-weight:700;">{label}</div>
                </div>
                """, unsafe_allow_html=True)

    if not any(completed.values()):
        st.markdown("<br>", unsafe_allow_html=True)
        st.warning("⚠️ Нет данных для экспорта. Пройдите хотя бы один шаг генерации.")
        return

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Выбор разделов ───────────────────────────────────────────
    st.markdown("#### 🗂️ Выберите разделы для экспорта")
    sel_cols = st.columns(5)
    selected: dict[str, bool] = {}
    for i, (key, (label, _)) in enumerate(STEP_LABELS.items()):
        with sel_cols[i]:
            selected[key] = st.checkbox(
                label,
                value=completed[key],
                disabled=not completed[key],
                key=f"exp_{key}",
            )

    export_content = {
        k.replace("_", " "): st.session_state.get(STEP_LABELS[k][1], "")
        for k in selected
        if selected[k]
    }
    export_content_raw = {
        k: st.session_state.get(v, "")
        for k, (_, v) in STEP_LABELS.items()
        if selected.get(k)
    }

    st.markdown("---")

    # ── Кнопки скачивания ────────────────────────────────────────
    st.markdown("#### 💾 Скачать файлы")
    col_docx, col_pdf, col_json = st.columns(3)

    with col_docx:
        st.markdown("""
        <div class="pg-card" style="text-align:center; padding:20px;">
            <div style="font-size:2.5rem;">📄</div>
            <h3 style="color:#A78BFA;">DOCX</h3>
            <p style="color:#64748B;font-size:.82rem;">Word-документ с форматированием</p>
        </div>
        """, unsafe_allow_html=True)
        try:
            docx_bytes = export_docx(export_content_raw, topic)
            st.download_button(
                label="⬇️ Скачать DOCX",
                data=docx_bytes,
                file_name=f"podcast_{topic[:25]}_{datetime.now().strftime('%Y%m%d')}.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                use_container_width=True,
                type="primary",
            )
        except Exception as e:
            st.error(f"Ошибка DOCX: {e}")

    with col_pdf:
        st.markdown("""
        <div class="pg-card" style="text-align:center; padding:20px;">
            <div style="font-size:2.5rem;">📕</div>
            <h3 style="color:#EC4899;">PDF</h3>
            <p style="color:#64748B;font-size:.82rem;">Готовый PDF для презентаций</p>
        </div>
        """, unsafe_allow_html=True)
        try:
            pdf_bytes = export_pdf(export_content_raw, topic)
            st.download_button(
                label="⬇️ Скачать PDF",
                data=pdf_bytes,
                file_name=f"podcast_{topic[:25]}_{datetime.now().strftime('%Y%m%d')}.pdf",
                mime="application/pdf",
                use_container_width=True,
                type="primary",
            )
        except Exception as e:
            st.error(f"Ошибка PDF: {e}")

    with col_json:
        st.markdown("""
        <div class="pg-card" style="text-align:center; padding:20px;">
            <div style="font-size:2.5rem;">💾</div>
            <h3 style="color:#F97316;">JSON</h3>
            <p style="color:#64748B;font-size:.82rem;">Сохранить проект для восстановления</p>
        </div>
        """, unsafe_allow_html=True)
        project_data = {k: st.session_state.get(k, "") for k in SESSION_KEYS}
        project_data["exported_at"] = datetime.now().isoformat()
        project_data["username"] = username
        json_str = json.dumps(project_data, ensure_ascii=False, indent=2)
        st.download_button(
            label="⬇️ Скачать проект (.json)",
            data=json_str.encode("utf-8"),
            file_name=f"podcast_project_{topic[:25]}_{datetime.now().strftime('%Y%m%d')}.json",
            mime="application/json",
            use_container_width=True,
        )

    # ── Загрузка из JSON ─────────────────────────────────────────
    st.markdown("---")
    st.markdown("#### 📂 Восстановить проект из JSON")
    st.markdown(
        "<p style='color:#94A3B8;font-size:.85rem;'>Загрузите ранее сохранённый .json файл "
        "— все данные восстановятся автоматически.</p>",
        unsafe_allow_html=True,
    )
    uploaded = st.file_uploader("Загрузите .json файл проекта", type=["json"])
    if uploaded:
        try:
            data = json.loads(uploaded.read().decode("utf-8"))
            restored = 0
            for key in SESSION_KEYS:
                if key in data and data[key]:
                    st.session_state[key] = data[key]
                    restored += 1
            st.success(f"✅ Проект восстановлен: {restored} полей загружено. Переходите к нужному шагу.")
            st.rerun()
        except Exception as e:
            st.error(f"Ошибка при загрузке файла: {e}")
