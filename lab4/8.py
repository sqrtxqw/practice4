def a(n):
    for i in range(2,n+1):
        c=0
        for j in range(1,i+1):
            if i%j==0:
                c+=1
        if c==2:
            yield i


n=int(input())
print(*a(n))
