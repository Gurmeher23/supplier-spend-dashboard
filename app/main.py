from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from . import analytics, nlq

app = FastAPI(title="Supplier Spend & Risk Dashboard", version="1.0.0")
_STATIC = Path(__file__).parent / "static"


class Question(BaseModel):
    question: str


@app.get("/", response_class=HTMLResponse)
async def index() -> str:
    return (_STATIC / "index.html").read_text()


@app.get("/api/spend/by-supplier")
async def by_supplier() -> dict:
    return analytics.spend_by_supplier()


@app.get("/api/spend/by-category")
async def by_category() -> dict:
    return analytics.spend_by_category()


@app.get("/api/risk/flags")
async def risk_flags() -> list[dict]:
    return analytics.all_flags()


@app.post("/api/ask")
async def ask(q: Question) -> dict:
    return nlq.answer(q.question)
