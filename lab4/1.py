def square_generator(n):
    for i in range(1,n + 1):
        yield i * i

n = int(input())
for value in square_generator(n):
    print(value)
    