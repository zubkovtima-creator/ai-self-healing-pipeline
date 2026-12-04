from fastapi import FastAPI
import time
import threading
import os

app = FastAPI()
memory_hog = []

@app.get("/fault/memory-leak")
def memory_leak():
    # Эмулируем утечку: просто добавляем данные в память
    for _ in range(100000):
        memory_hog.append(" " * 1024)
    return {"status": "leaking memory"}

@app.get("/fault/crash")
def crash():
    # Эмулируем падение процесса
    os._exit(1)

@app.get("/health")
def health():
    return {"status": "ok"}