"""Shortest indoor routes on a user-supplied graph."""

import heapq
import math


def analyze(data):
    nodes = set(data["nodes"])
    start, end = data["start"], data["end"]
    if start not in nodes or end not in nodes:
        raise ValueError("Unknown route endpoint")
    avoid = data.get("avoid_nodes", [])
    if not isinstance(avoid, list) or any(not isinstance(n, str) for n in avoid):
        raise ValueError("avoid_nodes must be a list of node names")
    avoid = set(avoid)
    if avoid - nodes:
        raise ValueError("Unknown nodes in avoid_nodes: " + ", ".join(sorted(avoid - nodes)))
    if start in avoid or end in avoid:
        raise ValueError("The start or destination cannot be excluded")
    speed = data.get("walking_mps", 1.2)
    if type(speed) not in (int, float) or not math.isfinite(speed) or speed <= 0:
        raise ValueError("Walking speed must be positive")
    closed = {frozenset(pair) for pair in data.get("closed", [])}
    graph = {n: [] for n in nodes}
    exclusions = {"closed_edges": 0, "inaccessible_edges": 0, "edges_at_avoided_nodes": 0}
    for edge in data["edges"]:
        a, b, meters = edge["from"], edge["to"], edge["meters"]
        if a not in nodes or b not in nodes or type(meters) not in (int, float) or not math.isfinite(meters) or meters <= 0:
            raise ValueError("Invalid edge")
        if frozenset((a, b)) in closed:
            exclusions["closed_edges"] += 1
        elif data.get("accessible") and not edge["accessible"]:
            exclusions["inaccessible_edges"] += 1
        elif a in avoid or b in avoid:
            exclusions["edges_at_avoided_nodes"] += 1
        else:
            graph[a].append((b, meters))
            graph[b].append((a, meters))
    distances, previous, queue = {start: 0}, {}, [(0, start)]
    while queue:
        cost, node = heapq.heappop(queue)
        if cost != distances[node]:
            continue
        if node == end:
            break
        for neighbor, meters in graph[node]:
            new = cost + meters
            if new < distances.get(neighbor, math.inf):
                distances[neighbor] = new
                previous[neighbor] = (node, meters)
                heapq.heappush(queue, (new, neighbor))
    metrics = {**exclusions, "avoided_nodes": len(avoid), "reachable": end in distances}
    if end not in distances:
        metrics["reachable_nodes"] = len(distances)
        return {"summary": "No route satisfies the selected constraints.", "rows": [], "metrics": metrics, "actionable": 1}
    path, node = [], end
    while node != start:
        parent, meters = previous[node]
        path.append((parent, node, meters))
        node = parent
    rows = [
        {"step": i, "from": a, "to": b, "meters": meters, "seconds": round(meters / speed)}
        for i, (a, b, meters) in enumerate(reversed(path), 1)
    ]
    metrics.update(distance_m=distances[end], estimated_seconds=round(distances[end] / speed), steps=len(rows))
    return {"summary": f"Shortest available route from {start} to {end}.", "rows": rows, "metrics": metrics, "actionable": 0}
