# Проект для воркшопа по автоматизации тестирования

Это общий репозиторий автотестов, над которым мы работаем командой!

## Что уже настроено

- Автотесты на `pytest` в папке `test/`
- CI на **GitHub Actions**: линтер на любой пуш, тесты на PR — подробности в разделе [«Как устроен CI»](#как-устроен-ci-githubworkflows)
- **Allure-отчёт**: артефакт в каждом прогоне Tests и живая версия на GitHub Pages после мерджа
- Защита ветки `main`: влить изменения можно только через `pull request` и только с зелёными тестами

## Что делаем на воркшопе

- Получаем доступ к репозиторию
- Клонируем репозиторий
- Создаём свою ветку
- Пишем один автотест
- Проверить стиль локально: `flake8 test/`
- Пушим ветку
- Смотрим результат в GitHub Actions
- Создаём pull request
- Проходим review и merge

## Шаги

- Склонировать репозиторий
- Установить зависимости: `pip install -r requirements.txt`
- Создать ветку `фамилия_ддмм`, например `ivanov_2305` и переключиться на нее: `git checkout -b ivanov_2305`
- Написать тест — один новый файл в папке `test/`, например `test/ivanov_completed_test.py`
- Запустить тесты: `pytest -s -v`
- Добавить файл в staging: `git add test/ivanov_completed_test.py`
- Сделать коммит: `git commit -m "Add test for task"`
- Запушить ветку: `git push -u origin ivanov_2305`
- Открыть вкладку **Actions** и дождаться прогона
- Создать pull request в `main` и приложить ссылку на прогон в Actions по своей ветке

## Правила

- Не трогать `.github/`, `pytest.ini`, `requirements.txt` и чужие тесты
- Один студент — один файл с тестом
- Красные PR не принимаются

## Как устроен CI (.github/workflows/)

Проверки разделены на два workflow:

| Файл | Когда запускается | Что делает |
|------|-------------------|------------|
| `lint.yml` | любой пуш, любой PR | flake8 — проверка стиля кода, ~1 минута |
| `tests.yml` | PR в main и пуш в main | прогон тестов + Allure-отчёт |

- **PR в main**: тесты запускаются до слияния. Пока `test` не зелёный,
  кнопка Merge заблокирована (это настраивается в Branch protection →
  required status checks, не в самом workflow).
- **Пуш в main (после мерджа)**: тесты прогоняются ещё раз, и свежий
  Allure-отчёт публикуется на GitHub Pages:
  https://<логин>.github.io/skypro_workshop_at/
- Если тесты упали — Allure-отчёт всё равно сохранится: во вкладке
  Actions открой прогон и скачай артефакт `allure-report`.

Разогнать любой workflow руками можно кнопкой **Run workflow**
на вкладке Actions (событие `workflow_dispatch`).

## Полезные ссылки

### Для работы над тестом
- [pytest](https://docs.pytest.org/) — документация по тестам, фикстурам, маркировкам
- [requests](https://requests.readthedocs.io/) — библиотека для HTTP-запросов
- [Faker](https://faker.readthedocs.io/) — генерация тестовых данных
- [Allure pytest](https://docs.qameta.io/allure-report/frameworks/python/pytest/) — разметка шагов и тайтлов
- [flake8](https://flake8.pycqa.org/en/latest/) — правила стиля, на которых падает Lint

### Про CI
- [Как создать pull request](https://docs.github.com/en/pull-requests)
- [Про GitHub Actions](https://docs.github.com/en/actions)
- [Синтаксис workflow](https://docs.github.com/en/actions/reference/workflow-syntax-for-github-actions) — что значит каждое поле в yml-файле
- [Защита веток](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) — почему Merge заблокирован, пока тесты красные
