n = int(input())
for i in range(n):
    a, b = input().split()
    a_rev = int(a[::-1])
    b_rev = int(b[::-1])
    s = a_rev + b_rev
    s_rev = int(str(s)[::-1])
    print(s_rev)
