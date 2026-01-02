import math
def find_area_circum(radius):
    return math.pi*(radius**2), 2*math.pi*radius


area,circum = find_area_circum(5)
print("Area is: ", round(area, 2))
print("Circumference is: ", round(circum, 1))
