"""Запуск FastAPI-версии:  python run.py  ->  http://127.0.0.1:8000  (нужен pip install -r requirements.txt)"""
import os

import uvicorn

from legalai import config  # noqa: F401  (читает .env до старта сервера)

if __name__ == "__main__":
    uvicorn.run("app.main:app", host=os.getenv("HOST", "127.0.0.1"), port=int(os.getenv("PORT", "8000")), reload=False)
