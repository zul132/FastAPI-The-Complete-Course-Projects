"""
Dictionaries Assignment
"""

my_vehicle = {
    "model": "Ford",
    "make": "Explorer",
    "year": 2018,
    "mileage": 40000
}

# My solution for task #1
for key in my_vehicle:
    print(key, my_vehicle[key])

print("---------------")

# Alternate Solution
for x, y in my_vehicle.items():
    print(x, y)

print("---------------")

vehicle2 = my_vehicle.copy()

vehicle2['number_of_tires'] = 4

vehicle2.pop("mileage")

for x in vehicle2:
    print(x)