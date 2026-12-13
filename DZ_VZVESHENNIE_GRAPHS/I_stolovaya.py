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

N, M = map(int, input().split())

graph = [[-1] * N for _ in range(N)]

for _ in range(M):
    s, e, l = map(int, input().split())
    s -= 1
    e -= 1
    #если дорога пустая или из кратных ребер берем минимум
    if graph[s][e] == -1 or l < graph[s][e]:
        graph[s][e] = l
        graph[e][s] = l

dist = floyd(graph, N)

best_stolovaya = 1
min_max_dist = float("inf")

#ищем минимальное расстояние из максимально удалённого здания
for i in range(N):
    max_dist = max(dist[i])
    if max_dist < min_max_dist:
        min_max_dist = max_dist
        best_stolovaya = i+1

print(best_stolovaya)
