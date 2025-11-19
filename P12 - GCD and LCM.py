import math

t = int(input())

for i in range(t):
    x, y = map(int, input().split())
    g = math.gcd(x, y)
    l = (x * y) // g
    print(g, l)
