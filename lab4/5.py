def a(n):
    for i in range(n,-1,-1):
        yield i

n=int(input())
for x in a(n):
    print(x)