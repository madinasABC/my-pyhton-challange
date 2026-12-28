#day 2 of 30 days
import math
first_name = "maddy"
last_name = "anonymous"
full_name = first_name + last_name
country = "Earth"
city = "some city"
age = 6
year = 2027
is_married = False
is_true = True
is_light_on = False
first_name, country, age = "maddy", "earth", "6"

print(type(first_name))
print(len(first_name))
print(len(last_name))
print(len(first_name) > len(last_name))

num_1 = 5
num_2 = 4
total = num_1 + num_2
diff = num_1 - num_2
product = num_2 * num_1
division = num_1 / num_2
remainder = num_2 % num_1
exp = num_1 ** num_2
floor_division = num_1 // num_2


radius = 30 #meters
area_of_the_circle = radius**2 * math.pi
circum_of_circle = radius*2*math.pi

print(area_of_the_circle)
print(circum_of_circle)

radius = float(input())
area_of_the_circle = radius**2 * math.pi
print(area_of_the_circle)

name = input()
surname = input()
country = input()
age = int(input())

help("keywords")
