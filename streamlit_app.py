import os
import streamlit as st

from core.main import OrionCore

st.set_page_config(
    page_title="ORION AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 ORION AI")
st.subheader("Universal Artificial Intelligence Platform")

st.markdown("---")
st.header("Центральная панель управления")

# Проверяем наличие API-ключа Gemini
api_key = os.getenv("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY")

if not api_key:
    st.error("Не найден GEMINI_API_KEY. Проверь настройки Secrets или переменные окружения.")
    st.stop()

os.environ["GEMINI_API_KEY"] = api_key

# История диалога
if "messages" not in st.session_state:
    st.session_state.messages = []

# Показываем предыдущие сообщения
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Поле для общения
task = st.chat_input("Напиши задачу для ORION AI...")

if task:
    st.session_state.messages.append({
        "role": "user",
        "content": task
    })

    with st.chat_message("user"):
        st.markdown(task)

    with st.chat_message("assistant"):
        with st.spinner("ORION AI думает..."):
            try:
                orion = OrionCore()
                answer = orion.ask_ai(task)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })
                st.markdown(answer)

            except Exception as e:
                st.error(f"Ошибка подключения к ИИ: {e}")

st.markdown("---")
st.header("Модули ORION AI")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("🔍 RESEARCH\n\nИсследования и аналитика")
    st.info("📄 DOCS\n\nРабота с документами")
    st.info("💼 BUSINESS\n\nБизнес-задачи")

with col2:
    st.info("💰 FINANCE\n\nФинансовая аналитика")
    st.info("🧠 MEMORY\n\nПамять системы")
    st.info("🛡️ SECURITY\n\nБезопасность")

with col3:
    st.info("🤖 AGENTS\n\nИИ-агенты")
    st.info("🎨 STUDIO\n\nТворческие задачи")
    st.info("⚙️ CORE\n\nЦентральное ядро")
