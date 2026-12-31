import os
from core.main import OrionCore


def main():
    if not os.getenv("GEMINI_API_KEY"):
        raise SystemExit("GEMINI_API_KEY не найден.")

    orion = OrionCore()

    answer = orion.ask_ai(
        "Ответь коротко: ORION AI подключён успешно."
    )

    if not answer or answer.startswith("Ошибка"):
        raise SystemExit(f"Проверка не пройдена: {answer}")

    print("Gemini API: подключение успешно!")
    print("Ответ модели:", answer)


if __name__ == "__main__":
    main()
