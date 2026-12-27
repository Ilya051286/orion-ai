import os
from core.main import OrionCore


def main():
    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit("API-ключ не найден.")

    orion = OrionCore()

    answer = orion.ask_ai(
        "Ответь коротко: ORION AI подключён успешно."
    )

    if not answer or answer.startswith("Ошибка"):
        raise SystemExit(f"Проверка не пройдена: {answer}")

    print("OpenAI API: подключение успешно!")
    print("Ответ модели:", answer)


if __name__ == "__main__":
    main()

