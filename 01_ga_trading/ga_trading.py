
print("Name: M N THANEESH REDDY")
print("USN: 1WA24CS163")
print("GA - Trading Strategy Parameters")
print()

import random

prices = [100, 102, 105, 108, 104, 110, 115, 112, 107, 103,
          99, 95, 97, 101, 105, 110, 115, 112, 119, 125]
rng = random.Random(163)

def moving_average(window):
    return [None] * (window - 1) + [
        sum(prices[i - window + 1:i + 1]) / window
        for i in range(window - 1, len(prices))
    ]

def profit(pair):
    fast, slow = map(moving_average, pair)
    bought = None
    total = 0
    for i in range(pair[1], len(prices) - 1):
        if fast[i - 1] <= slow[i - 1] and fast[i] > slow[i] and bought is None:
            bought = prices[i + 1]
        elif fast[i - 1] >= slow[i - 1] and fast[i] < slow[i] and bought is not None:
            total += prices[i + 1] - bought
            bought = None
    if bought is not None:
        total += prices[-1] - bought
    return total

choices = [(a, b) for a in range(2, 6) for b in range(a + 1, 11)]
population = rng.choices(choices, k=20)
for _ in range(25):
    elite = sorted(population, key=profit, reverse=True)[:8]
    children = [elite[0]]
    while len(children) < 20:
        a, b = rng.sample(elite, 2)
        child = (a[0], b[1])
        if child not in choices or rng.random() < 0.2:
            child = rng.choice(choices)
        children.append(child)
    population = children

best = max(population, key=profit)
print("Illustrative prices; simulated one-share trades")
print("Fast MA window:", best[0])
print("Slow MA window:", best[1])
print(f"Simulated profit before costs: {profit(best):.2f}")
