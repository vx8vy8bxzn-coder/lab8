"""Оценка по стобалльной шкале."""


class Score:
    """Хранит целое число баллов от 0 до 100 включительно."""

    def __init__(self, points: int) -> None:
        """Создаёт оценку с проверкой начальных баллов."""
        self.points = points

    @property
    def points(self) -> int:
        """Возвращает текущее количество баллов."""
        return self._points

    @points.setter
    def points(self, value: int) -> None:
        """Меняет баллы, только если новое значение допустимо."""
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Количество баллов должно быть целым числом")
        if not 0 <= value <= 100:
            raise ValueError("Количество баллов должно быть от 0 до 100")
        self._points = value
