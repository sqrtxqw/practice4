def a(n,m):
    for i in range(n,m+1):
        yield i * i

n,m=map(int,input().split())
for x in a(n,m):
    print(x)