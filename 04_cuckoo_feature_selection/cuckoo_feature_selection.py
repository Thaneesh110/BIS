print("Name: M N THANEESH REDDY")
print("USN: 1WA24CS163")
print("Cuckoo Search - ML Feature Selection")
print()

import random

rng = random.Random(163)
features = ["F1", "F2", "F3", "F4", "F5"]
train = [([0, 0, 1, 4, 2], 0), ([1, 0, 3, 1, 5], 0),
         ([0, 1, 6, 3, 1], 0), ([8, 8, 6, 5, 4], 1),
         ([9, 8, 1, 0, 5], 1), ([8, 9, 3, 4, 2], 1)]
validation = [([1, 1, 3, 4, 5], 0), ([0, 2, 1, 0, 4], 0),
              ([7, 9, 3, 1, 2], 1), ([9, 7, 6, 3, 1], 1)]

def accuracy(mask):
    correct = 0
    for row, label in validation:
        nearest = min(train, key=lambda sample: sum(
            (sample[0][i] - row[i]) ** 2
            for i, selected in enumerate(mask) if selected))
        correct += nearest[1] == label
    return correct / len(validation)

def fitness(mask):
    return accuracy(mask) - 0.1 * sum(mask) / len(features) if any(mask) else -1

def random_mask():
    return [rng.randint(0, 1) for _ in features]

nests = [random_mask() for _ in range(5)]
for _ in range(20):
    for i, mask in enumerate(nests):
        child = mask[:]
        jump = min(len(features), int(rng.paretovariate(1.5)))
        for j in rng.sample(range(len(features)), jump):
            child[j] = 1 - child[j]
        if fitness(child) > fitness(mask):
            nests[i] = child
    nests.sort(key=fitness, reverse=True)
    nests[-1] = random_mask()

best = max(nests, key=fitness)
selected = [name for name, bit in zip(features, best) if bit]
print("Classifier: 1-nearest neighbor on illustrative data")
print("Best feature mask:", best)
print("Selected features:", ", ".join(selected))
print(f"Validation accuracy: {accuracy(best):.0%}")
print(f"Fitness: {fitness(best):.3f}")
