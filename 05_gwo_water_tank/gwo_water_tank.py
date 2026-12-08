print("Name: M N THANEESH REDDY")
print("USN: 1WA24CS163")
print("GWO - Cylindrical Water Tank")
print()

import math
import random

rng = random.Random(163)
volume = 1000

def height(radius):
    return volume / (math.pi * radius ** 2)

def area(radius):
    return 2 * math.pi * radius ** 2 + 2 * math.pi * radius * height(radius)

wolves = [rng.uniform(2, 10) for _ in range(16)]
best = min(wolves, key=area)

for step in range(45):
    leaders = sorted(wolves, key=area)[:3]
    a = 2 * (1 - step / 45)
    next_wolves = [best]
    for radius in wolves[1:]:
        candidates = []
        for leader in leaders:
            coefficient = a * (2 * rng.random() - 1)
            distance = abs(2 * rng.random() * leader - radius)
            candidates.append(leader - coefficient * distance)
        updated = sum(candidates) / len(candidates)
        next_wolves.append(max(2, min(10, updated)))
    wolves = next_wolves
    best = min(wolves, key=area)

print("Closed cylinder volume: 1000 cm^3")
print(f"Radius: {best:.3f} cm")
print(f"Height: {height(best):.3f} cm")
print(f"Minimum surface area found: {area(best):.3f} cm^2")
