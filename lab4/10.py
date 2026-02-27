def a(n, k):
    for _ in range(k):
        for item in n:
            yield item

n = input().split()
k = int(input())

print(*a(n, k))