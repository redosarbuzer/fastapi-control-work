# Контрольная работа по Git и GitHub Actions

Учебное приложение на Python и FastAPI. Маршрут `GET /` возвращает приветствие, а `GET /health` — состояние сервера.

## Локальный запуск в PowerShell

Выполните из корня репозитория с установленным Python 3.12.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m uvicorn main:app
```

После запуска доступны [сервер](http://127.0.0.1:8000/), [проверка состояния](http://127.0.0.1:8000/health) и [документация API](http://127.0.0.1:8000/docs).

## Проверка

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Два теста проверяют код ответа и JSON обоих маршрутов.

## Связь локального Git с GitHub

Команды ниже показывают, как была настроена связь с репозиторием [redosarbuzer/fastapi-control-work](https://github.com/redosarbuzer/fastapi-control-work).

```powershell
git init -b main
git add .
git commit -m "Add FastAPI server and CI"
git remote add origin https://github.com/redosarbuzer/fastapi-control-work.git
git push -u origin main
```

Команда `git remote -v` выводит адрес удалённого репозитория, а `git branch -vv` показывает, что ветка `main` отслеживает `origin/main`.

## GitHub Actions

[FastAPI CI](.github/workflows/ci.yml) запускается при отправке изменений в `main` и для pull request в эту ветку. GitHub запускает задачу на Ubuntu, устанавливает Python 3.12 и зависимости, затем выполняет `python -m pytest -q`. Результат доступен на вкладке [Actions](https://github.com/redosarbuzer/fastapi-control-work/actions). Для ручного запуска выберите **FastAPI CI** и нажмите **Run workflow**.

[Руководство GitHub по тестированию Python](https://docs.github.com/en/actions/tutorials/build-and-test-code/python)
