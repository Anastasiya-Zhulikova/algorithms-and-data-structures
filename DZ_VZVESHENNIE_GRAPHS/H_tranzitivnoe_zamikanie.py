#транзитивное замыкание - это таблица, которая показывает,
#можно ли попасть из одной вершины в другую

def floyd(graph, N):
    dist = [[float("inf")] * N for _ in range(N)]

    for i in range(N):
        for j in range(N):
            #0 - нельзя попасть в город
            if graph[i][j] != 0:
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

for i in range(N):
    for j in range(N):
        if dist[i][j] == float("inf"):
            print(0, end=" ")
        else:
            print(1, end=" ")
    print()
