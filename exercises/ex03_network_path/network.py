"""หาเส้นทางที่ latency รวมต่ำที่สุดระหว่างอุปกรณ์ในเครือข่าย (Dijkstra)"""

from __future__ import annotations

import heapq
import math

# adjacency list: node -> {neighbor: latency_ms}
Graph = dict[str, dict[str, float]]


def build_graph(links: list[tuple[str, str, float]], bidirectional: bool = True) -> Graph:
    """สร้าง graph จากรายการ link (a, b, latency_ms)

    - ทุก node ที่ปรากฏใน links ต้องเป็น key ของ graph แม้จะไม่มี edge ออก
    - ถ้ามี link ซ้ำระหว่างคู่เดียวกัน ให้เก็บค่า latency ที่ต่ำที่สุด
    - latency ติดลบไม่ได้ ให้ raise ValueError
    """
    graph: Graph = {}
    for a, b, latency in links:
        if latency < 0:
            raise ValueError(f"latency ติดลบไม่ได้: {a} -> {b} = {latency}")
        graph.setdefault(a, {})[b] = latency
        graph.setdefault(b, {})
        if bidirectional:
            graph[b][a] = latency
    return graph


def shortest_path(graph: Graph, src: str, dst: str) -> tuple[float, list[str]]:
    """คืน (latency รวม, เส้นทาง) จาก src ไป dst

    - เส้นทางเริ่มที่ src และจบที่ dst เช่น ["core-sw", "gpu-sw", "gpu-node-1"]
    - ถ้า src == dst คืน (0.0, [src])
    - ถ้าไปไม่ถึง คืน (math.inf, [])
    - ถ้า src หรือ dst ไม่อยู่ใน graph ให้ raise KeyError
    """
    if src not in graph or dst not in graph:
        raise KeyError(f"ไม่พบ node: {src if src not in graph else dst}")

    dist: dict[str, float] = {src: 0.0}
    prev: dict[str, str] = {}
    visited = {src}
    heap: list[tuple[float, str]] = [(0.0, src)]

    while heap:
        d, node = heapq.heappop(heap)
        if node == dst:
            break
        for neighbor, latency in graph[node].items():
            if neighbor in visited:
                continue
            visited.add(neighbor)
            new_dist = d + latency
            dist[neighbor] = new_dist
            prev[neighbor] = node
            heapq.heappush(heap, (new_dist, neighbor))

    path = [dst]
    while path[-1] != src:
        path.append(prev[path[-1]])
    return dist[dst], path


def path_latency(graph: Graph, path: list[str]) -> float:
    """รวม latency ตามเส้นทางที่ให้มา ถ้ามีช่วงไหนไม่มี link ให้ raise ValueError"""
    # TODO: ยังไม่ได้เขียน
    raise NotImplementedError
