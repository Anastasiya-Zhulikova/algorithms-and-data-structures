import heapq

def dijkstra_heap(graph, start, end):
    n = len(graph)
    dist = [10**18] * (n+1)
    dist[start] = 0

    pq = [(0, start)]
    heapq.heapify(pq)

    while pq:
        cur_dist, cur_vertex = heapq.heappop(pq)

        if cur_vertex == end:
            return dist[end]

        if dist[cur_vertex] < cur_dist:
            continue

        for neighbour, weight in graph[cur_vertex]:
            new_dist = cur_dist + weight
            if new_dist < dist[neighbour]:
                dist[neighbour] = new_dist
                heapq.heappush(pq, (new_dist, neighbour))

    return -1


N, K = map(int, input().split())

graph = [[] for _ in range(N+1)]
for _ in range(K):
    a, b, l = map(int, input().split())
    graph[a].append((b, l))
    graph[b].append((a, l))
A, B = map(int, input().split())
print(dijkstra_heap(graph, A, B))