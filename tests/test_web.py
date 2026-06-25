from fastapi.testclient import TestClient

from cable_span_calc.web.app import create_app


def test_web_index_loads():
    client = TestClient(create_app())

    response = client.get("/")

    assert response.status_code == 200
    assert "CableSpanCalc" in response.text


def test_health_endpoint():
    client = TestClient(create_app())

    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_calculate_endpoint_returns_metrics_and_plot():
    client = TestClient(create_app())

    response = client.post("/api/calculate", json={})

    assert response.status_code == 200
    payload = response.json()
    assert payload["results"]["max_tensile_load"] > 0
    assert payload["results"]["sag"] > 0
    assert payload["plot_data_url"].startswith("data:image/png;base64,")
