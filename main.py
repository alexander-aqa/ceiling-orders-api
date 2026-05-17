from fastapi import FastAPI

app = FastAPI(title="Натяжные потолки API")

@app.get("/")
def root():
    return {"message": "Сервер работает! Пет-проект запущен."}

@app.get("/health")
def health():
    return {"status": "ok", "message": "API жив и здоров"}

@app.get("/ping")
def ping():
    return {"ping": "pong"}

@app.get("/info")
def info():
    return {"name": "Натяжные потолки API", "version": "1.0"}