def floyd(graph, n):
    dist = [[float("inf")] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            if graph[i][j] != -1:
                dist[i][j] = graph[i][j]
            if i == j:
                dist[i][j] = 0

    for k in range(n):
        for i in range(n):
            for j in range(n):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    return dist

N, s, t = map(int, input().split())
graph = [list(map(int, input().split())) for _ in range(N)]

ans = floyd(graph, N)

if ans[s-1][t-1] == float("inf"):
    print(-1)
else:
    print(ans[s-1][t-1])