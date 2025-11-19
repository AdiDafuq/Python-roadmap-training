n = int(input())
i = 1
last = ""

while n > 0:
    if n > 0:
        n = n - i
        last = "Ramesh"
    if n > 0:
        n = n - (2 * i)
        last = "Suresh"
    i = i + 1

print(last)
