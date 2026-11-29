n,m=map(int,input().split())
a=[]
for i in range(n):
    row=list(map(int,input().split()))
    a.append(row)
res=0
for i in range(n):
    for j in range(m):
        for x in range(n):
            for y in range(m):
                if i==x and j==y:
                    continue
                if a[i][j]==a[x][y] and abs(i-x)==abs(j-y):
                    res+=1

print(res)
