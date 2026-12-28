import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="ORION AI",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 ORION AI")
st.subheader("Universal Artificial Intelligence Platform")

st.markdown("---")
st.header("Центральная панель управления")

# Проверяем наличие API-ключа
if "OPENAI_API_KEY" not in st.secrets:
    st.error("Не найден OPENAI_API_KEY. Проверь настройки Secrets.")
    st.stop()

# Подключаем OpenAI
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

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
                response = client.responses.create(
                    model="gpt-6-luna",
                    instructions=(
                        "Ты ORION AI — универсальный ИИ-помощник. "
                        "Отвечай полезно, понятно и структурированно. "
                        "Поддерживай русский, английский и немецкий языки."
                    ),
                    input=st.session_state.messages
                )

                answer = response.output_text
                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Ошибка подключения к ИИ: {e}")

st.markdown("---")
st.header("Модули ORION AI")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("🔎 RESEARCH\n\nИсследования и аналитика")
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
