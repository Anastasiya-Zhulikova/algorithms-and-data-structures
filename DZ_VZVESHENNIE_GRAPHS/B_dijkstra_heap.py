import heapq

INF = 2009000999


def dijkstra_heap(graph, start):
    dist = {node: INF for node in graph}
    dist[start] = 0

    pq = [(0, start)]
    heapq.heapify(pq)

    while pq:
        cur_dist, cur_vertex = heapq.heappop(pq)

        if dist[cur_vertex] < cur_dist:
            continue

        for neighbor, weight in graph[cur_vertex].items():
            new_dist = cur_dist + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))

    return dist.values()


NUM = int(input())

for _ in range(NUM):
    N, M = map(int, input().split())

    graph = {i: {} for i in range(N)}
    for _ in range(M):
        u, v, w = map(int, input().split())
        if v not in graph[u] or w < graph[u][v]:
            graph[u][v] = w
            graph[v][u] = w

    start = int(input())
    print(*dijkstra_heap(graph, start))