n, m = map(int, input().split())

edges = []
for _ in range(m):
    edges.append(list(map(int, input().split())))

flag = True
for i in range(1, n+1):
    for j in range(i+1, n+1):
        if [i, j] not in edges and [j, i] not in edges:
            flag = False
            break
    if flag is False:
        break

if flag is True:
    print("YES")
else:
    print("NO")
