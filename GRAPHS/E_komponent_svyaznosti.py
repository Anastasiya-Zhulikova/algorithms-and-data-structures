import sys
sys.setrecursionlimit(300000)

def DFS(start):
    visited[start] = True
    comp.append(start)
    if start in graph:
        for v in graph[start]:
            if visited[v] is False:
                DFS(v)


n, m = list(map(int, input().split()))
visited = [False] * (n+1)
graph = {}

for _ in range(m):
    i, j = list(map(int, input().split()))
    if i in graph:
        graph[i].append(j)
    else:
        graph[i] = [j]

    if j in graph:
        graph[j].append(i)
    else:
        graph[j] = [i]

components = []

for i in range(1, n+1):
    if visited[i] is False:
        comp = []
        DFS(i)
        components.append(comp)

print(len(components))
for comp in components:
    print(len(comp))
    print(*comp)