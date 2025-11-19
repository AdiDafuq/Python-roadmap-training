t = int(input())

for i in range(t):
    a, b = input().split()
    a = int(a)
    b = int(b)

    cycle = [a**1 % 10, a**2 % 10, a**3 % 10, a**4 % 10]
    index = (b - 1) % 4
    result = cycle[index]

    print(result)
