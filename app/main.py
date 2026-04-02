from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel
from pathlib import Path
import os

app = FastAPI()

LOG_PATH = os.getenv("LOG_PATH", "/app/logs/app.log")
LOG_FILE = Path(LOG_PATH)

WELCOME_MESSAGE = os.getenv("WELCOME_MESSAGE", "Welcome to the custom app")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
LOG_FILE.touch(exist_ok=True)

class LogRequest(BaseModel):
    message: str

@app.get("/")
def root():
    return WELCOME_MESSAGE

@app.get("/status")
def status():
    return {"status": "ok"}

@app.post("/log")
def write_log(payload: LogRequest):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{LOG_LEVEL}] {payload.message}\n")
    return {"result": "written"}

@app.get("/logs", response_class=PlainTextResponse)
def read_logs():
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        return f.read()