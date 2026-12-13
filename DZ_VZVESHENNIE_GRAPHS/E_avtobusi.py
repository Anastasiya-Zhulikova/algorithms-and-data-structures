def dijkstra_buses(graph, start, end):
    n = len(graph)
    visited = [False] * n
    time = [float("inf")] * n
    time[start] = 0

    for _ in range(n):
        min_time = float("inf")
        min_index = -1
        for i in range(n):
            if visited[i] is False and time[i] < min_time:
                min_time = time[i]
                min_index = i

        if min_index == -1:
            break

        visited[min_index] = True
        for t_start, v, t_end in graph[min_index]:
            if time[min_index] <= t_start and t_end < time[v]:
                time[v] = t_end

    if time[end] == float("inf"):
        return -1
    return time[end]


N = int(input()) #число деревень
start, end = map(int, input().split()) #откуда и куда
R = int(input()) #количество автобусных рейсов (ребра)

graph = [[] for _ in range(N)]
for _ in range(R):
    u, t_start, v, t_end = map(int, input().split())
    graph[u-1].append((t_start, v-1, t_end))

print(dijkstra_buses(graph, start-1, end-1))