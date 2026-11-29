import math
import queue

n = int(input())
a = []
for _ in range(n):
    a.append(input().split())

graph = {i+1: [] for i in range(n)}
for i in range(n):
    for j in range(n):
        if a[i][j] == "1":
            graph[i+1].append(j+1)

s, end = map(int, input().split())

dist = [math.inf] * (n+1)
dist[s] = 0
visited = [False] * (n+1)

q = queue.Queue()
q.put(s)
visited[s] = True

parent = [-1] * (n+1)
while not q.empty():
    node = q.get()
    for neighbour in graph[node]:
        if visited[neighbour] is False:
            q.put(neighbour)
            visited[neighbour] = True
            dist[neighbour] = dist[node]+1
            parent[neighbour] = node

if dist[end] == math.inf:
    print(-1)
elif dist[end] == 0:
    print(0)
else:
    print(dist[end])
    path = []
    curr = end
    while curr != -1:
        path.append(curr)
        curr = parent[curr]
    print(*path[::-1])