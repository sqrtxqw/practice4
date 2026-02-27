def main():
    t = int(input().strip())
    g = 0  # global
    n = 0  # nonlocal (in outer)
    # inner's local variable is created per command but doesn't persist

    for _ in range(t):
        scope, val = input().split()
        val = int(val)

        if scope == "global":
            g += val
        elif scope == "nonlocal":
            n += val
        elif scope == "local":
            # does nothing to g or n
            pass

    print(g, n)

if __name__ == "__main__":
    main()



