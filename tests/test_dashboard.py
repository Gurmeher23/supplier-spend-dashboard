from app import analytics


def test_spend_by_supplier_orders_desc():
    s = analytics.spend_by_supplier()
    vals = list(s.values())
    assert vals == sorted(vals, reverse=True)
    assert s["Acme Steel"] == 210000


def test_concentration_flag_detects_dominant_supplier():
    flags = analytics.concentration_flags()
    # Acme Steel = 210k of 255k raw-materials spend -> >50%
    assert any(f["supplier"] == "Acme Steel" and f["category"] == "raw-materials" for f in flags)


def test_late_delivery_flagged():
    flags = analytics.late_delivery_flags()
    assert any(f["supplier"] == "Nordwerk" and f["days_late"] == 12 for f in flags)
    assert any(f["supplier"] == "FastFix" and f["days_late"] == 20 for f in flags)


def test_price_anomaly_flagged():
    flags = analytics.price_anomaly_flags()
    assert any(f["supplier"] == "BoltCo" for f in flags)   # 0.35 vs median ~0.20


def test_index_and_api_endpoints(client):
    assert client.get("/").status_code == 200
    assert "Supplier" in client.get("/").text
    assert client.get("/api/spend/by-category").json()["raw-materials"] == 255000
    assert isinstance(client.get("/api/risk/flags").json(), list)


def test_nl_query(client):
    r = client.post("/api/ask", json={"question": "which suppliers concentrate spend?"}).json()
    assert "concentrat" in r["answer"].lower() or r.get("flags")
    r2 = client.post("/api/ask", json={"question": "show me late deliveries"}).json()
    assert any(f["type"] == "late-delivery" for f in r2["flags"])
