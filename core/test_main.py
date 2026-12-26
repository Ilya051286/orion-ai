from main import OrionCore

orion = OrionCore()

tests = [
    ("Найди информацию о рынке", "RESEARCH"),
    ("Проанализируй PDF документ", "DOCS"),
    ("Изучи продажи и клиентов", "BUSINESS"),
    ("Рассчитай бюджет и финансы", "FINANCE"),
    ("Привет, как дела?", "GENERAL"),
]

for request, expected in tests:
    result = orion.classify_task(request)

    print("Запрос:", request)
    print("Ожидалось:", expected)
    print("Получено:", result)

    assert result == expected, "Ошибка классификации!"

print("Все тесты успешно пройдены!") = OrionCore()

tests = [
    ("Найди информацию о рынке", "RESEARCH"),
    ("Проанализируй PDF документ", "DOCS"),
    ("Изучи продажи и клиентов", "BUSINESS"),
    ("Рассчитай бюджет и финансы", "FINANCE"),
    ("Привет, как дела?", "GENERAL"),
]

for request, expected in tests:
    result = orion.classify_task(request)

    print("Запрос:", request)
    print("Ожидалось:", expected)
    print("Получено:", result)

    assert result == expected, "Ошибка классификации!"
