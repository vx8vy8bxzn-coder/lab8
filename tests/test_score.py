"""Проверки свойства points у класса Score."""

import pytest

from lab8_score.score import Score


@pytest.mark.parametrize("points", [0, 60, 100])
def test_accepts_valid_points(points: int) -> None:
    """Начальное значение хранится, включая обе границы."""
    assert Score(points).points == points


def test_updates_points() -> None:
    """Присваивание допустимого значения обновляет оценку."""
    score = Score(60)

    score.points = 85

    assert score.points == 85


@pytest.mark.parametrize("points", [-1, 101])
def test_rejects_points_outside_scale(points: int) -> None:
    """Некорректное присваивание оставляет прежнее значение."""
    score = Score(60)

    with pytest.raises(ValueError, match="от 0 до 100"):
        score.points = points

    assert score.points == 60


@pytest.mark.parametrize("points", [True, 60.5, "60"])
def test_rejects_non_integer_points(points: object) -> None:
    """Логическое, дробное и строковое значения отклоняются."""
    with pytest.raises(TypeError, match="целым числом"):
        Score(points)
