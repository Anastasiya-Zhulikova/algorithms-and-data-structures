def floyd(graph, N):
    dist = [[float("inf")] * N for _ in range(N)]

    for i in range(N):
        for j in range(N):
            if graph[i][j] != -1:
                dist[i][j] = graph[i][j]
            if i == j:
                dist[i][j] = 0

    for k in range(N):
        for i in range(N):
            for j in range(N):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    return dist

N = int(input())
graph = [list(map(int, input().split())) for _ in range(N)]

dist = floyd(graph, N)

ans = float("inf")
for i in range(N):
    #путь отрицательной длины, сколь угодно большой по модулю
    if dist[i][i] < 0:
        ans = -1
        break
    #поиск минимума
    for j in range(N):
        if i != j and dist[i][j] < ans:
            ans = dist[i][j]

print(ans)