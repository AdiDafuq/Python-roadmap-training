a = 10
b = 25
c = 15

first_check = a if (a > b and a > c) else None
second_check = b if (b > c) else c

maximum = first_check if first_check is not None else second_check

print("Maximum number is:", maximum)
