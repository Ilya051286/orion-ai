class OrionCore:

    def __init__(self):
        self.name = "ORION AI"

    def classify_task(self, request):

        request = request.lower()

        if any(word in request for word in [
            "найди", "исследуй", "информация", "поиск"
        ]):
            return "RESEARCH"

        if any(word in request for word in [
            "документ", "pdf", "word", "текст"
        ]):
            return "DOCS"

        if any(word in request for word in [
            "бизнес", "продажи", "клиенты"
        ]):
            return "BUSINESS"

        if any(word in request for word in [
            "деньги", "финансы", "бюджет"
        ]):
            return "FINANCE"

        return "GENERAL"


if __name__ == "__main__":

    orion = OrionCore()

    print("ORION AI запущен")
    print("Введите свою задачу:")

    user_request = input("> ")

    agent = orion.classify_task(user_request)

    print("Выбран модуль:", agent)
