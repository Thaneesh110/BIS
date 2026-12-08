print("Name: M N THANEESH REDDY")
print("USN: 1WA24CS163")
print("Parallel Cellular Algorithm - Grid Shortest Path")
print()

grid = ["S.........", ".######...", "......#...", ".####.#...",
        "....#.#...", ".##.#.#...", "....#.....", ".######...",
        "..........", ".........G"]
start, goal = (0, 0), (9, 9)
size = len(grid)
inf = float("inf")

def neighbors(row, col):
    for y, x in [(row - 1, col), (row + 1, col),
                 (row, col - 1), (row, col + 1)]:
        if 0 <= y < size and 0 <= x < size and grid[y][x] != "#":
            yield y, x

distance = [[inf] * size for _ in grid]
distance[goal[0]][goal[1]] = 0
while True:
    updated = [row[:] for row in distance]
    for y in range(size):
        for x in range(size):
            if grid[y][x] != "#" and (y, x) != goal:
                closest = min((distance[r][c] for r, c in neighbors(y, x)),
                              default=inf)
                updated[y][x] = closest + 1
    if updated == distance:
        break
    distance = updated

if distance[start[0]][start[1]] == inf:
    print("No path exists")
else:
    picture = [list(row) for row in grid]
    cell = start
    while cell != goal:
        cell = min(neighbors(*cell), key=lambda p: distance[p[0]][p[1]])
        if cell != goal:
            picture[cell[0]][cell[1]] = "*"
    print("S = start, G = goal, # = wall, * = path")
    print("Shortest path length:", distance[start[0]][start[1]])
    for row in picture:
        print("".join(row))
