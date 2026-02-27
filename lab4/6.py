def fibonacci_generator(n):
    a, b = 0, 1
    count = 0
    while count < n:
        yield a
        a, b = b, a + b
        count += 1

if __name__ == "__main__":
    n = int(input().strip())
    fib_sequence = list(fibonacci_generator(n))
    print(",".join(map(str, fib_sequence)))