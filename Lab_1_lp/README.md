# DeepSeek Chat — веб-чат с AI

## Описание

Веб-приложение для общения с AI (DeepSeek V4.1 Flash) через WebSocket.
- Бэкенд: Python 3.15, FastAPI, один файл `chat_server.py` (≤150 строк).
- Фронтенд: чистый JavaScript без фреймворков, один файл `index.html` (≤50 строк).
- Протокол: WebSocket (`/ws`), страница чата отдаётся по `GET /`.
- API-ключ DeepSeek передаётся только через переменную окружения `DEEPSEEK_API_KEY`, в коде не хранится.

## Способ запуска

```powershell
# 1. Перейти в папку
cd C:\Users\User\PycharmProjects\lange_prog

# 2. Задать ключ (PowerShell, текущая сессия)
$env:DEEPSEEK_API_KEY="sk-ваш_ключ"

# 3. Запустить сервер из папки с chat_server.py и index.html
uvicorn chat_server:app --reload

# 4. Открыть в браузере
# http://127.0.0.1:8000
