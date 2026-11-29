n, m = map(int, input().split())

edges = []
for _ in range(m):
    u, v = map(int, input().split())
    edges.append([u, v])

perm = list(map(int, input().split()))

pos = [0] * (n+1)
for i in range(n):
    vertices = perm[i]
    pos[vertices] = i

ans = "YES"
for u, v in edges:
    if pos[u] > pos[v]:
        ans = "NO"
        break

print(ans)
