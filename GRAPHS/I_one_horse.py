import math
import queue

n = int(input())
x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())

moves = [
    (-2, -1), (-2, 1), (-1, -2), (-1, 2),
    (1, -2),  (1, 2),  (2, -1),  (2, 1)
]

graph = {}
for x in range(1, n+1):
    for y in range(1, n+1):
        graph[(x, y)] = []
        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            if 1 <= nx <= n and 1 <= ny <= n:
                graph[(x, y)].append((nx, ny))

#BFS
s = (x1, y1)
end = (x2, y2)

dist = {v: math.inf for v in graph}
dist[s] = 0
visited = {v: False for v in graph}
parent = {v: None for v in graph}

q = queue.Queue()
q.put(s)
visited[s] = True

while not q.empty():
    node = q.get()
    for neighbour in graph[node]:
        if visited[neighbour] is False:
            q.put(neighbour)
            visited[neighbour] = True
            dist[neighbour] = dist[node]+1
            parent[neighbour] = node

print(dist[end])

path = []
curr = end
while curr is not None:
    path.append(curr)
    curr = parent[curr]

for x, y in path[::-1]:
    print(x, y)