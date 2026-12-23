"""Regression checks for graph boundaries, scenario semantics and input integrity."""
import json

import pytest
from fastapi.testclient import TestClient

from api.main import app
from engine.allocation import allocate_budget
from engine.graph import build_graph
from engine.pipeline import Intervention, Scenario, StressOverride, score_network
from engine.transform import TransformError, _number, build_id_map


@pytest.mark.parametrize("field,value", [
    ("annual_value_cr", -1), ("annual_value_cr", float("inf")),
    ("exposure_pct", -0.1), ("exposure_pct", float("nan")),
])
def test_bad_edge(network, field, value):
    network["edges"][0][field] = value
    with pytest.raises(ValueError):
        build_graph(network)


@pytest.mark.parametrize("table,key", [("nodes", "node_id"), ("edges", "edge_id")])
def test_duplicate_identity(network, table, key):
    network[table][1][key] = network[table][0][key]
    with pytest.raises(ValueError):
        build_graph(network)
    result = TestClient(app).post("/api/simulate", json={"network": network, "scenario": {}})
    assert result.status_code == 422
    assert "input" not in result.json()["detail"][0]


def test_bad_archive_values():
    for value in ("nan", "inf", "typo"):
        with pytest.raises(TransformError):
            _number({"x": value}, "x")
    with pytest.raises(TransformError):
        build_id_map([{"company_id": "a"}] * 2)


def test_fractional_budget(network):
    result = allocate_budget(network, 0.029)
    assert result["allocated_cr"] <= 0.029
    assert result["budget_cr"] == 0.02


def test_zero_payment_does_not_block_upstream_relief(network):
    funded = Scenario(interventions=(Intervention("N042", 2.04),))
    extra = funded.with_interventions([Intervention("N118", 0)])
    assert score_network(network, funded) == score_network(network, extra)


def test_cyclic_and_disconnected(network):
    nodes = network["nodes"][:3]
    ids = [n["node_id"] for n in nodes]
    edges = [dict(network["edges"][i], supplier_id=ids[i], buyer_id=ids[1-i],
                  exposure_pct=1.0) for i in range(2)]
    network.update(nodes=nodes, edges=edges, stress_signals=[])
    network["meta"].update(node_count=3, edge_count=2)
    scenario = Scenario(stress_overrides=(StressOverride(ids[0], 0.4), StressOverride(ids[1], 0.2)))
    result = score_network(network, scenario)
    assert json.dumps(result, allow_nan=False) == json.dumps(score_network(network, scenario))
    scores = {s["node_id"]: s["fragility"] for s in result["scores"]}
    assert scores[ids[2]] == 0
    assert all(0 < scores[k] <= 1 for k in ids[:2])


def test_nonfinite_request_does_not_break_error_serialization():
    response = TestClient(app).post("/api/allocate", content='{"budget_cr":1e999}',
                                    headers={"Content-Type": "application/json"})
    assert response.status_code == 422
