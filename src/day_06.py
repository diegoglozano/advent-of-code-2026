from collections import deque
from functools import reduce


def bfs(adj: dict[str, list[int]], start) -> dict[str, int]:
    visited = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in adj[node]:
            if neighbor not in visited:
                visited[neighbor] = visited[node] + 1
                queue.append(neighbor)
    return visited

with open("data/day_06.txt") as f:
    data = f.read()

adj = {}
for row in data.split():
    key, value = row.split("-")
    values = value.split(",")
    if key not in adj:
        adj[key] = set()
    for v in values:
        adj[key].add(v)
        if v not in adj:
            adj[v] = set()
        adj[v].add(key)

corners = [k for k, v in adj.items() if len(v) == 2]

distances = []
for corner in corners:
    distance = bfs(adj, corner)
    distances.append(distance)

distances = [
    d.items() for d in distances
]
print(
    reduce(
        lambda x, y: set(x).intersection(set(y)),
        distances,
    )
)
