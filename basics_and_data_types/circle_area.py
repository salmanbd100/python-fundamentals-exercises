# Area of a Circle: Write a function to calculate the area of a circle given its radius.

import math

def circle_area(radius):
    return math.pi * radius ** 2

r = float(input("Enter the radious of circle: "))

area = circle_area(r)

print(f"The area of the circle with radius {r} is {area:.2f}")