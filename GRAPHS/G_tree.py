def DFS_color(v, parent):
    global cycle
    color[v] = "grey"
    for w in graph[v]:
        if w == parent:
            continue
        if color[w] == "white":
            DFS_color(w, v)
        if color[w] == "grey":
            cycle = True
    color[v] = "black"

def DFS(start):
    visited[start] = True
    for v in graph[start]:
        if visited[v] is False:
            DFS(v)

n, m = list(map(int, input().split()))
graph = {i+1: set() for i in range(n)}
cycle = False

for _ in range(m):
    i, j = list(map(int, input().split()))
    graph[i].add(j)
    graph[j].add(i)

visited = [False] * (n+1)
color = ["white"] * (n+1)

DFS(1)
for i in range(1, n+1):
    DFS_color(i, -1)

if visited.count(False) == 1 and cycle is False:
    print("YES")
else:
    print("NO")