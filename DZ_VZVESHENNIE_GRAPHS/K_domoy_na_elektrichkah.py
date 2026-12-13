def dijkstra_buses(graph, start, end):
    n = len(graph)
    visited = [False] * n
    time = [float("inf")] * n
    time[start] = 0

    for _ in range(n):
        min_time = float("inf")
        min_index = -1
        for i in range(n):
            if not visited[i] and time[i] < min_time:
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

N, E = map(int, input().split()) #количество станций и финальная
M = int(input()) #количество рейсов (дорог)

graph = [[] for _ in range(N)]

for _ in range(M):
    nums = list(map(int, input().split())) #расписание одной электрички:
    #nums[0] - сколько остановок, nums[1:3] - (первая + время), nums[3:5] - (вторая + время) и т. д.
    pairs = []
    for i in range(1, len(nums), 2):
        #индекс станции и время прибытия на станцию
        pairs.append((nums[i]-1, nums[i+1]))

    for i in range(len(pairs)-1):
        u, t_start = pairs[i]
        v, t_end = pairs[i+1]
        graph[u].append((t_start, v, t_end))

print(dijkstra_buses(graph, 0, E-1))
