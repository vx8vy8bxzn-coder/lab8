# Лабораторная работа №8

Лукьянова Юлия Владимировна, группа 221341, вариант 9, лабораторная №8

Пакет хранит оценки по стобалльной шкале. У класса `Score` есть свойство
`points` с геттером и сеттером. Сеттер проверяет баллы и сохраняет старое
значение, если новое выходит за пределы шкалы.

- Среднее №1. Проект, зависимости и их версии описаны в `pyproject.toml`
  и `poetry.lock`.
- Среднее №6. Правила flake8 находятся в `.flake8`.
- Среднее №9. Класс со свойством находится в `src/lab8_score/score.py`.
- Повышенное №2. GitHub Actions запускает pytest и flake8 на ветке `main`
  и в pull request. Тесты лежат в `tests/`.
- Повышенное №9. Poetry собирает пакет `lab8-lukyanova-score`.
  Для загрузки на TestPyPI используется `.github/workflows/publish.yml`.

## Установка и проверки

Установите Poetry 2.2.1 с помощью Python 3.13. Команды для проекта
запускайте из корня репозитория.

```bash
poetry install
poetry run pytest -q
poetry run flake8 src tests
```

```python
from lab8_score.score import Score

score = Score(60)
score.points = 85
print(score.points)  # 85
```

Этот пример можно запустить в интерпретаторе `poetry run python`.

## Сборка и публикация

`poetry build` создаёт wheel и архив исходников в `dist/`.
Рабочий процесс «Публикация на TestPyPI» запускается вручную из ветки
`main`, проверяет проект, собирает его и загружает на TestPyPI.

Перед первым запуском добавьте издателя на странице
[TestPyPI Publishing](https://test.pypi.org/manage/account/publishing/).
Параметры издателя:

| Поле | Значение |
| --- | --- |
| PyPI Project Name | `lab8-lukyanova-score` |
| Owner | `vx8vy8bxzn-coder` |
| Repository name | `lab8` |
| Workflow name | `publish.yml` |
| Environment name | `testpypi` |

Версия 0.1.0 опубликована на [TestPyPI](https://test.pypi.org/project/lab8-lukyanova-score/0.1.0/).
Сборка и загрузка видны в [GitHub Actions](https://github.com/vx8vy8bxzn-coder/lab8/actions/runs/47676881339).
Установку и работу класса можно проверить так:

```bash
python -m pip install --index-url https://test.pypi.org/simple/ --no-deps lab8-lukyanova-score==0.1.0
python -c 'from lab8_score.score import Score; print(Score(85).points)'
```

[Документация Poetry](https://python-poetry.org/docs/cli/) ·
[Документация Trusted Publishing](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/)
