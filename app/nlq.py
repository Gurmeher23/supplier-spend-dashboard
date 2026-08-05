"""A lightweight natural-language query layer over the spend data.

It maps common procurement questions to the analytics functions deterministically, so
the feature runs with no LLM key. For open-ended questions it is designed to hand off to
my procurement-RAG assistant (github.com/Gurmeher23/procurement-rag-assistant); this module
is the structured-query fast path.
"""
from __future__ import annotations

from . import analytics


def answer(question: str) -> dict:
    q = question.lower()
    if "risk" in q or "flag" in q:
        flags = analytics.all_flags()
        return {"answer": f"{len(flags)} risk flag(s) found.", "flags": flags}
    if "categor" in q:
        return {"answer": "Spend by category.", "data": analytics.spend_by_category()}
    if "concentrat" in q or "exceed" in q or "%" in q or "percent" in q:
        return {"answer": "Suppliers concentrating category spend.",
                "flags": analytics.concentration_flags()}
    if "late" in q or "deliver" in q:
        return {"answer": "Late deliveries.", "flags": analytics.late_delivery_flags()}
    if "top" in q or "supplier" in q or "spend" in q:
        return {"answer": "Spend by supplier (highest first).",
                "data": analytics.spend_by_supplier()}
    return {"answer": "Try asking about spend by supplier/category, risk flags, "
            "concentration, or late deliveries.", "data": {}}
