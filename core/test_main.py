import pytest

from main import OrionCore


@pytest.fixture
def orion():
    return OrionCore()


@pytest.mark.parametrize(
    "request, expected",
    [
        ("Найди информацию о рынке", "RESEARCH"),
        ("Проанализируй PDF документ", "DOCS"),
        ("Изучи продажи и клиентов", "BUSINESS"),
        ("Рассчитай бюджет и финансы", "FINANCE"),
        ("Привет, как дела?", "GENERAL"),
        ("Покажи новости рынка", "RESEARCH"),
        ("Подготовь текстовый документ", "DOCS"),
        ("Рассчитай расходы", "FINANCE"),
        ("Помоги с маркетингом", "BUSINESS"),
        ("Расскажи анекдот", "GENERAL"),
    ],
)
def test_classify_task(orion, request, expected):
    result = orion.classify_task(request)

    assert result == expected


def test_classification_is_case_insensitive(orion):
    assert orion.classify_task("ПРИВЕТ") == "GENERAL"


def test_empty_request(orion):
    assert orion.classify_task("") == "GENERAL"


def test_unknown_request(orion):
    assert orion.classify_task("Расскажи интересную историю") == "GENERAL"
