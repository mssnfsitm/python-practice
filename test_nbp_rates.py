import requests

import nbp_rates


class FakeResponse:
    def raise_for_status(self):
        pass

    def json(self):
        return {"rates": [{"effectiveDate": "2026-12-03", "mid": 4.5}]}


def fake_get(url, timeout=10):
    return FakeResponse()


def test_get_rates_without_internet(monkeypatch):
    monkeypatch.setattr(requests, "get", fake_get)

    data = nbp_rates.get_rates()

    assert data["rates"][0]["mid"] == 4.5