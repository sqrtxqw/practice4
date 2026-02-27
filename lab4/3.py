def a(n):
    for i in range(n+1):
        if i%3==0 and i%4==0:
            yield i

n=int(input())
for x in a(n):
    print(x)