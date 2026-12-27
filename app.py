import os
import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="ORION AI",
    page_icon="🌌",
    layout="centered"
)

st.title("🌌 ORION AI")
st.caption("Твоя универсальная платформа искусственного интеллекта")

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error("API-ключ не найден. Проверь настройки приложения.")
    st.stop()

client = OpenAI(api_key=api_key)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Напиши свой вопрос ORION AI...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("ORION AI думает..."):
            try:
                response = client.responses.create(
                    model="gpt-6.3-astra",
                    input=[
                        {
                            "role": "system",
                            "content": (
                                "Ты ORION AI — универсальный "
                                "ИИ-помощник. Отвечай полезно, "
                                "понятно и на языке пользователя."
                            )
                        },
                        *st.session_state.messages
                    ]
                )

                answer = response.output_text
                st.markdown(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as error:
                st.error(f"Ошибка при обращении к ИИ: {error}")
