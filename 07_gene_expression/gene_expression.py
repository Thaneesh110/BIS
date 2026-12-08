print("Name: M N THANEESH REDDY")
print("USN: 1WA24CS163")
print("GEP - Symbolic Regression")
print()

import random

rng = random.Random(164)
data = [(1, 3), (2, 7), (3, 13), (4, 21)]
ops = {"+": lambda a, b: a + b,
       "-": lambda a, b: a - b,
       "*": lambda a, b: a * b}
terminals = ["x", "1", "2"]
head, length = 3, 7

def choices(i):
    return list(ops) + terminals if i < head else terminals

def decode(gene):
    children, end, i = {}, 1, 0
    while i < end:
        if gene[i] in ops:
            children[i] = (end, end + 1)
            end += 2
        i += 1
    return children

def evaluate(gene, tree, i, x):
    token = gene[i]
    if i not in tree:
        return x if token == "x" else int(token)
    a, b = tree[i]
    return ops[token](evaluate(gene, tree, a, x), evaluate(gene, tree, b, x))

def formula(gene, tree, i=0):
    if i not in tree:
        return gene[i]
    a, b = tree[i]
    return f"({formula(gene, tree, a)} {gene[i]} {formula(gene, tree, b)})"

def error(gene):
    tree = decode(gene)
    return sum((evaluate(gene, tree, 0, x) - y) ** 2 for x, y in data) / len(data)

def select(population):
    return min(rng.sample(population, 3), key=error)

population = [[rng.choice(choices(i)) for i in range(length)] for _ in range(50)]
for generation in range(101):
    best = min(population, key=error)
    if error(best) == 0 or generation == 100:
        break
    next_population = [best]
    while len(next_population) < 50:
        first, second = select(population), select(population)
        cut = rng.randrange(1, length) if rng.random() < 0.7 else length
        child = first[:cut] + second[cut:]
        for i in range(length):
            if rng.random() < 0.1:
                child[i] = rng.choice(choices(i))
        next_population.append(child)
    population = next_population

print("Training data:", data)
print("Generation:", generation)
print("Chromosome:", " ".join(best))
print("Discovered formula:", formula(best, decode(best)))
print(f"Mean squared error: {error(best):.2f}")
