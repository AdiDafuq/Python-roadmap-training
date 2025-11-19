amount = int(input())
den = int(input())

notes_100 = 0
notes_50 = 0
notes_20 = 0
notes_10 = 0
notes_5 = 0
notes_2 = 0
notes_1 = 0

match den:
    case 100:
        notes_100 = amount // 100
        amount = amount % 100
    case 50:
        notes_50 = amount // 50
        amount = amount % 50
    case 20:
        notes_20 = amount // 20
        amount = amount % 20
    case 10:
        notes_10 = amount // 10
        amount = amount % 10
    case 5:
        notes_5 = amount // 5
        amount = amount % 5
    case 2:
        notes_2 = amount // 2
        amount = amount % 2
    case 1:
        notes_1 = amount // 1
        amount = amount % 1

notes_20 += amount // 20
amount = amount % 20
notes_10 += amount // 10
amount = amount % 10
notes_5 += amount // 5
amount = amount % 5
notes_2 += amount // 2
amount = amount % 2
notes_1 += amount // 1
amount = amount % 1

print("100 rupees note:", notes_100)
print("50 rupees note:", notes_50)
print("20 rupees note:", notes_20)
print("10 rupees note:", notes_10)
print("5 rupees note:", notes_5)
print("2 rupees note:", notes_2)
print("1 rupees note:", notes_1)

