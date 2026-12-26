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
        """Определяет категорию пользовательского запроса."""

        if not isinstance(request, str):
            raise TypeError("Запрос должен быть текстом.")

        request = " ".join(request.casefold().split())

        if not request:
            return "GENERAL"

        for category, keywords in self.categories.items():
            if any(word in request for word in keywords):
                return category

        return "GENERAL"


if __name__ == "__main__":
    orion = OrionCore()

    print("ORION AI запущен!")
    print("Введите свою задачу:")

    user_request = input("> ")

    agent = orion.classify_task(user_request)

    print("Выбранный модуль:", agent)
