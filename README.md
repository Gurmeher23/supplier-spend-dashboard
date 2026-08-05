# supplier-spend-dashboard

An **end-to-end procurement product feature**: a FastAPI backend that turns raw purchase lines
into **spend analytics** and **supplier-risk signals**, a **served UI** (spend bars, a risk-flag
feed, and an ask-a-question box), and a **natural-language query** endpoint, data -> API -> UI.

I built it to close the one gap my other procurement repos leave: they are headless agents/APIs,
this ships a *user-facing feature end to end*. It also unifies them, the NL query layer is designed
to hand open-ended questions to my
[procurement-RAG assistant](https://github.com/Gurmeher23/procurement-rag-assistant), and the
lines could be fed by my
[invoice/PO agent](https://github.com/Gurmeher23/agentic-invoice-exception-handler).

## What it demonstrates

- **Full-stack feature**: FastAPI JSON API + a self-contained HTML/JS dashboard served at `/`
  (spend-by-supplier bars, a live risk-flag feed, an interactive query box).
- **Real analytics**: spend by supplier/category, and three supplier-risk signals,
  **concentration** (a supplier dominating a category), **price anomaly** (a line far above the
  supplier's own median unit price), and **late delivery**.
- **Natural-language query** endpoint that maps procurement questions to the analytics, with a
  documented hand-off to the LLM RAG assistant for open-ended questions (no LLM key needed to run).
- **Tested**: 6 pytest cases across analytics, every risk signal, the served page and the NL endpoint.

## Run it

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload      # open http://127.0.0.1:8000  (dashboard) and /docs (API)
pytest -q
```

## Tech

Python 3.12 - FastAPI - vanilla HTML/JS UI (no framework) - spend & supplier-risk analytics -
natural-language query - pytest.
