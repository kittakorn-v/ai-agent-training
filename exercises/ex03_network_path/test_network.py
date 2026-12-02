import math

import pytest

from exercises.ex03_network_path.network import build_graph, path_latency, shortest_path
from exercises.ex03_network_path.topology import LAB_LINKS


@pytest.fixture
def lab():
    return build_graph(LAB_LINKS)


# ---- build_graph ----

def test_every_node_is_a_key():
    g = build_graph([("a", "b", 1.0)], bidirectional=False)
    assert set(g) == {"a", "b"}
    assert g["b"] == {}


def test_bidirectional_adds_both_directions():
    g = build_graph([("a", "b", 2.0)])
    assert g["a"]["b"] == 2.0
    assert g["b"]["a"] == 2.0


def test_duplicate_link_keeps_lowest_latency():
    g = build_graph([("a", "b", 5.0), ("a", "b", 3.0), ("b", "a", 4.0)])
    assert g["a"]["b"] == 3.0
    assert g["b"]["a"] == 3.0


def test_negative_latency_rejected():
    with pytest.raises(ValueError):
        build_graph([("a", "b", -1.0)])


# ---- shortest_path ----

def test_direct_link(lab):
    assert shortest_path(lab, "storage-sw", "nas") == (0.2, ["storage-sw", "nas"])


def test_prefers_lower_total_latency_over_fewer_hops():
    g = build_graph([("a", "b", 10.0), ("a", "c", 1.0), ("c", "b", 1.0)])
    assert shortest_path(g, "a", "b") == (2.0, ["a", "c", "b"])


def test_lab_dev_workstation_to_nas(lab):
    total, path = shortest_path(lab, "dev-ws-1", "nas")
    assert path == ["dev-ws-1", "office-sw", "core-sw", "storage-sw", "nas"]
    assert total == pytest.approx(1.5)


def test_lab_gpu_node_to_nas_avoids_slow_link(lab):
    total, path = shortest_path(lab, "gpu-node-1", "nas")
    assert path == ["gpu-node-1", "gpu-sw", "core-sw", "storage-sw", "nas"]
    assert total == pytest.approx(1.0)


def test_lab_vpn_to_gpu_node(lab):
    total, path = shortest_path(lab, "vpn-gw", "gpu-node-2")
    assert path == ["vpn-gw", "core-sw", "gpu-sw", "gpu-node-2"]
    assert total == pytest.approx(1.2)


def test_same_source_and_destination(lab):
    assert shortest_path(lab, "nas", "nas") == (0.0, ["nas"])


def test_unreachable_returns_inf():
    g = build_graph([("a", "b", 1.0), ("c", "d", 1.0)])
    assert shortest_path(g, "a", "d") == (math.inf, [])


def test_directed_graph_respects_direction():
    g = build_graph([("a", "b", 1.0)], bidirectional=False)
    assert shortest_path(g, "b", "a") == (math.inf, [])


def test_unknown_node_raises(lab):
    with pytest.raises(KeyError):
        shortest_path(lab, "core-sw", "printer")


# ---- path_latency ----

def test_path_latency(lab):
    assert path_latency(lab, ["vpn-gw", "core-sw", "gpu-sw"]) == pytest.approx(1.1)


def test_path_latency_single_node(lab):
    assert path_latency(lab, ["nas"]) == 0.0


def test_path_latency_missing_link(lab):
    with pytest.raises(ValueError):
        path_latency(lab, ["nas", "gpu-node-1"])


def test_shortest_path_matches_path_latency(lab):
    total, path = shortest_path(lab, "edge-fw", "dev-ws-2")
    assert path_latency(lab, path) == pytest.approx(total)
