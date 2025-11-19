import math

radius = 42
angle_degrees = 60
angle_radians = math.radians(angle_degrees)

arc_length = radius * angle_radians
square_side = arc_length / 4
square_area = square_side * square_side

print("Arc length:", arc_length)
print("Side of square:", square_side)
print("Area of square:", square_area)
