"""API local de tarefas do exercício 4.1."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Lista de tarefas")


@app.get("/health")
async def health():
    return {"status": "ok"}
