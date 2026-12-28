import streamlit as st

st.set_page_config(
    page_title="ORION AI",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 ORION AI")
st.subheader("Universal Artificial Intelligence Platform")

st.markdown("---")

st.header("Центральная панель управления")

task = st.text_area(
    "Какую задачу поручить ORION AI?",
    placeholder="Опиши свою задачу..."
)

if st.button("🚀 Запустить ORION AI"):
    if task.strip():
        st.info("Задача принята. Подключение ИИ будет добавлено следующим этапом.")
        st.write("Твоя задача:", task)
    else:
        st.warning("Сначала введи задачу.")

st.markdown("---")

st.subheader("Модули ORION AI")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("🔍 RESEARCH\n\nИсследования и аналитика")

with col2:
    st.info("📄 DOCS\n\nРабота с документами")

with col3:
    st.info("💼 BUSINESS\n\nБизнес-задачи")

col4, col5, col6 = st.columns(3)
