def DFS(v):
    global cycle
    color[v] = "grey"
    for w in graph[v]:
        if color[w] == "white":
            DFS(w)
        if color[w] == "grey":
            cycle = True
    color[v] = "black"

n = int(input())
a = []
for _ in range(n):
    a.append(input().split())
graph = {i+1: set() for i in range(n)}
for i in range(n):
    for j in range(n):
        if a[i][j] == "1":
            graph[i+1].add(j+1)

color = ["white"] * (n+1)
cycle = False
for v in range(1, n+1):
    if color[v] == "white":
        DFS(v)
    if cycle is True:
        print(1)
        break
else:
    print(0)