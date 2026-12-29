from main import OrionCore

orion = OrionCore()

tests = [
    ("Найди информацию о рынке", "RESEARCH"),
    ("Проанализируй PDF документ", "DOCS"),
    ("Изучи продажи и клиентов", "BUSINESS"),
    ("Рассчитай бюджет и финансы", "FINANCE"),
    ("Привет, как дела?", "GENERAL"),
]

for "user_input, expected",
    [
        ("Найди информацию о рынке", "RESEARCH"),
        ("Проанализируй PDF документ", "DOCS"),
        ("Изучи продажи и клиентов", "BUSINESS"),
        ("Рассчитай бюджет", "FINANCE"),
        ("Привет, как дела?", "GENERAL"),
        ("Покажи новости рынка", "RESEARCH"),
        ("Подготовь текстовый документ", "DOCS"),
        ("Рассчитай расходы", "FINANCE"),
        ("Помоги с маркетингом", "BUSINESS"),
        ("Расскажи анекдот", "GENERAL"),
    ],
)
def test_classify_task(orion, user_input, expected):
    result = orion.classify_task(user_input)

    assert result == expected

