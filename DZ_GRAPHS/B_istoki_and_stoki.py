n = int(input())
a = []
for _ in range(n):
    a.append(input().split())

ist = []
st = []

for i in range(n):
    flag_ist = True
    flag_st = True
    for j in range(n):
        if a[i][j] == "1":  #выходит ребро
            flag_st = False
        if a[j][i] == "1":  #входит ребро
            flag_ist = False
    if flag_ist:
        ist.append(i+1)
    if flag_st:
        st.append(i+1)

print(len(ist))
for el in ist:
    print(el)

print(len(st))
for el in st:
    print(el)