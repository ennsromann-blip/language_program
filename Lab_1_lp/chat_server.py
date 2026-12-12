import os, json, urllib.request
from pathlib import Path
from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse

app = FastAPI()
BASE_DIR = Path(__file__).resolve().parent
DEEPSEEK_URL = "https://api.deepseek.com/chat/completions"

def call_deepseek(history: list) -> str:
    api_key = os.environ.get("DEEPSEEK_API_KEY")
    if not api_key:
        return "Ошибка: переменная окружения DEEPSEEK_API_KEY не установлена"
    payload = {
        "model": "deepseek-flash",
        "messages": history,
        "stream": False,
    }
    req = urllib.request.Request(
        DEEPSEEK_URL,
        data=json.dumps(payload).encode(),
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read())
            return data["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Ошибка вызова API: {str(e)}"

@app.get("/", response_class=HTMLResponse)
async def index():
    html_path = BASE_DIR / "index.html"
    return HTMLResponse(content=html_path.read_text(encoding="utf-8"))

@app.websocket("/ws")
async def ws_endpoint(ws: WebSocket):
    await ws.accept()
    history = [{"role": "system", "content": "You are a helpful assistant."}]
    try:
        while True:
            user_msg = await ws.receive_text()
            history.append({"role": "user", "content": user_msg})
            reply = call_deepseek(history)
            history.append({"role": "assistant", "content": reply})
            await ws.send_text(reply)
    except Exception:
        await ws.close()