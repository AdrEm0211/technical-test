import pytest
from src.services.api_service import APIService

class FakeResponse:
    def __init__(self, json_data=None, status_code=200, raise_exc=False):
        self._json = json_data or {}
        self.status_code = status_code
        self.raise_exc = raise_exc

    def raise_for_status(self):
        if self.raise_exc:
            raise Exception("HTTP error")

    def json(self):
        return self._json

def test_fetch_success(monkeypatch):
    """Debe devolver el JSON esperado en caso de éxito"""
    def fake_get(url, timeout):
        return FakeResponse({"value": 80, "category": "medium"})
    monkeypatch.setattr("requests.get", fake_get)

    api = APIService("http://fake-api", "USER123")
    result = api.fetch()
    assert result["value"] == 80
    assert result["category"] == "medium"

def test_fetch_retries_and_fails(monkeypatch):
    """Debe reintentar y fallar después de max_retries"""
    calls = {"count": 0}

    def fake_get(url, timeout):
        calls["count"] += 1
        raise Exception("Network down")

    monkeypatch.setattr("requests.get", fake_get)

    api = APIService("http://fake-api", "USER123", max_retries=2, backoff=0.01)
    with pytest.raises(Exception):
        api.fetch()
    # Debe haberse llamado max_retries + 1 veces
    assert calls["count"] == 3
