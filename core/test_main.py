import pytest

from main import OrionCore


@pytest.fixture
def orion():
    return OrionCore()


@pytest.mark.parametrize(
    "user_input, expected",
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


def test_classification_is_case_insensitive(orion):
    assert orion.classify_task("ПРИВЕТ") == "GENERAL"


def test_empty_request(orion):
    assert orion.classify_task("") == "GENERAL"


def test_unknown_request(orion):
    assert orion.classify_task("xyz123") == "GENERAL"
