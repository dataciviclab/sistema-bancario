"""Contratto del preprocess World Bank: passa da HttpClient e pagina l'API."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest

pytest.importorskip("lab_connectors.http")

MODULE_PATH = (
    Path(__file__).resolve().parent.parent
    / "datasets"
    / "wb-financial"
    / "preprocess.py"
)


def _load_module():
    spec = importlib.util.spec_from_file_location("wb_financial_preprocess", MODULE_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class _Response:
    def __init__(self, status_code: int, payload):
        self.status_code = status_code
        self.content = json.dumps(payload).encode("utf-8")


class _Result:
    def __init__(self, response=None, err=None):
        self.response = response
        self.err = err

    @property
    def is_ok(self) -> bool:
        return self.response is not None and self.err is None


class _Client:
    def __init__(self, results):
        self._results = list(results)
        self.calls = []

    def get(self, url: str, **kwargs):
        self.calls.append(url)
        return self._results.pop(0)


def test_fetch_indicator_usa_il_client_e_pagina():
    mod = _load_module()
    page1 = [{"pages": 2}, [{"date": "2024", "value": 1.0}]]
    page2 = [{"pages": 2}, [{"date": "2023", "value": 2.0}]]
    client = _Client([_Result(_Response(200, page1)), _Result(_Response(200, page2))])

    rows = mod.fetch_indicator("FB.BNK.CAPA.ZS", client)

    assert [r["value"] for r in rows] == [1.0, 2.0]
    assert len(client.calls) == 2
    assert "page=2" in client.calls[1]


def test_fetch_indicator_errore_di_trasporto():
    mod = _load_module()
    client = _Client([_Result(err=TimeoutError("read timed out"))])

    with pytest.raises(RuntimeError, match="GET .* fallita"):
        mod.fetch_indicator("FB.BNK.CAPA.ZS", client)


def test_fetch_indicator_errore_http():
    mod = _load_module()
    client = _Client([_Result(_Response(502, "bad gateway"))])

    with pytest.raises(RuntimeError, match="HTTP 502"):
        mod.fetch_indicator("FB.BNK.CAPA.ZS", client)
