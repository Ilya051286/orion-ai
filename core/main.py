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
               "найди", "информация", "поиск",
               "исследуй", "рынок"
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
