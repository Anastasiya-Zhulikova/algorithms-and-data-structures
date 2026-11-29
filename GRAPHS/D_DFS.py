def DFS(start):
    visited[start] = True
    for v in graph[start]:
        if visited[v] is False:
            DFS(v)


n, s = list(map(int, input().split()))
visited = [False] * (n+1)

graph = {}
for i in range(n):
    row = input().split()
    graph[i+1] = []
    #переводим в список смежности
    for j in range(n):
        if row[j] == "1":
            graph[i+1].append(j+1)

DFS(s)
print(visited.count(True))
