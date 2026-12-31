import os

class OrionCore:
    """Центральное ядро платформы ORION AI."""

    def __init__(self):
        self.name = "ORION AI"

        self.categories = {
            "RESEARCH": [
                "найди", "найти", "исследуй", "изучи",
                "информация", "информацию", "поиск",
                "рынок", "новости", "сравни"
            ],

            "DOCS": [
                "документ", "документы", "pdf",
                "word", "текст", "файл",
                "прочитай", "проанализируй документ"
            ],

            "BUSINESS": [
                "бизнес", "продажи", "продажи",
                "клиенты", "компания", "предпринимательство",
                "маркетинг", "прибыль", "конкуренты"
            ],

            "FINANCE": [
                "деньги", "финансы", "бюджет",
                "рассчитай", "расходы", "доходы",
                "инвестиции", "стоимость", "платежи"
            ]
        }
    def ask_ai(self, request):
        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            return "Ошибка: API-ключ не найден."

        try:
            from openai import OpenAI

            client = OpenAI(api_key=api_key)

            agent = self.classify_task(request)

            context = ""

            if agent == "RESEARCH":
                from research.search import search_web

                results = search_web(request)

                if isinstance(results, dict) and "results" in results:
                    snippets = []
                    for item in results["results"]:
                        title = item.get("title", "")
                        content = item.get("content", "")
                        url = item.get("url", "")
                        snippets.append(f"{title}\n{content}\n{url}")
                    context = "\n\n".join(snippets)

            if context:
                prompt = (
                    f"Используй результаты поиска ниже, чтобы ответить на вопрос.\n\n"
                    f"Вопрос: {request}\n\n"
                    f"Результаты поиска:\n{context}\n\n"
                    f"Ответь кратко и по делу, укажи источники."
                )
            else:
                prompt = request

            response = client.responses.create(
                model="gpt-4o-mini",
                input=prompt,
            )

            return response.output_text

        except ImportError:
            return "Ошибка: библиотека openai не установлена."
        except Exception as error:
            return f"Ошибка OpenAI: {error}"
    def classify_task(self, request):
             request = request.lower()

            # Анализ бизнеса
             if any(word in request for word in [
                "бизнес", "продажи", "клиенты", "выручка",
                "прибыль", "маркетинг"
             ]):
               return "BUSINESS"

            # Работа с документами
             if any(word in request for word in [
                "документ", "pdf", "word", "текст"
             ]):
               return "DOCS"

             # Финансы
             if any(word in request for word in [
               "деньги", "финансы", "бюджет",
               "расходы", "доходы"
             ]):
               return "FINANCE"

             # Исследования
             if any(word in request for word in [
               "найди", "найти",
               "информация", "информацию",
               "поиск", "исследуй", "изучи",
               "рынок", "рынка", "рынке",
               "новости", "новость", "сравни"
             ]):
               return "RESEARCH"

             return "GENERAL"
if __name__ == "__main__":
    orion = OrionCore()

    print("ORION AI запущен!")
    print("Введите свою задачу:")

    user_request = input("> ")

    agent = orion.classify_task(user_request)

    print("Выбранный модуль:", agent)

    answer = orion.ask_ai(user_request)
    print("Ответ ORION AI:", answer)
