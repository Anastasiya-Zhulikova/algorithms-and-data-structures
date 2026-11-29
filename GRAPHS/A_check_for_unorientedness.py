n = int(input())
a = []
for _ in range(n):
    a.append(input().split())

flag = True
for i in range(n):
    for j in range(n):
        if i == j and a[i][j] != "0":
            flag = False
            break
        if a[i][j] != a[j][i]:
            flag = False
            break
if flag is True:
    print("YES")
else:
    print("NO")
