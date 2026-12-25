# DevOps Homework API

Учебный FastAPI-сервис с двумя маршрутами:

- `GET /` — возвращает сообщение о работе сервиса.
- `GET /health` — возвращает статус `ok` для проверки доступности.
- `/docs` — автоматически созданная документация FastAPI.

## Локальный запуск без Docker

Нужен Python 3.10 или новее.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn main:app --reload
```


Откройте `http://127.0.0.1:8000/`, `http://127.0.0.1:8000/health` или `http://127.0.0.1:8000/docs`.
Остановить сервер: `Ctrl+C`.

## Запуск через Docker Compose

Нужен установленный и запущенный Docker Desktop (или Docker Engine с Compose).

```bash
docker compose up --build
```

Сервис будет доступен на `http://localhost:8000`. Проверка: `http://localhost:8000/health`.
Остановить: `Ctrl+C`, затем `docker compose down`.

В Compose и Dockerfile настроена health-проверка через `/health`.