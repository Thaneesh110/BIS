print("Name: M N THANEESH REDDY")
print("USN: 1WA24CS163")
print("PSO - Function Minimization")
print()

import random

rng = random.Random(163)

def objective(point):
    x, y = point
    return x * x + y * y

positions = [[rng.uniform(-5, 5) for _ in range(2)] for _ in range(15)]
speeds = [[0, 0] for _ in positions]
personal = [p[:] for p in positions]
best = min(personal, key=objective)[:]

for _ in range(60):
    for i, point in enumerate(positions):
        for j in range(2):
            own = personal[i][j] - point[j]
            social = best[j] - point[j]
            speeds[i][j] = (0.6 * speeds[i][j]
                            + 1.4 * rng.random() * own
                            + 1.4 * rng.random() * social)
            point[j] = max(-5, min(5, point[j] + speeds[i][j]))
        if objective(point) < objective(personal[i]):
            personal[i] = point[:]
        if objective(personal[i]) < objective(best):
            best = personal[i][:]

print("Objective: f(x, y) = x^2 + y^2")
print(f"x = {best[0]:.6f}, y = {best[1]:.6f}")
print(f"Minimum value found: {objective(best):.3e}")
