#Дерево: связный граф, без циклов, где точек n, а ребер n-1

def DFS(v):
    visited[v] = True
    for w in graph[v]:
        if not visited[w]:
            ans.append((v, w))
            DFS(w)

n, m = map(int, input().split())
graph = {i+1: set() for i in range(n)}

for _ in range(m):
    u, v = map(int, input().split())
    graph[u].add(v)
    graph[v].add(u)

visited = [False] * (n + 1)
ans = []

DFS(1)

for u, v in ans:
    print(u, v)