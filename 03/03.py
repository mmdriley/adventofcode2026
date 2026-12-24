from collections import defaultdict

forest = []
with open('03.txt') as f:
    for l in f:
        forest.append(l.strip())

assert len(forest) == len(forest[0])
N = len(forest)

trees = []
trees_rev = {}

for i, r in enumerate(forest):
    for j, c in enumerate(r):
        if c == '#':
            trees.append((i, j))
            trees_rev[(i, j)] = len(trees)

N_trees = len(trees)

aligned_squares = 0
squares = 0
for a in range(N_trees):
    for b in range(a + 1, N_trees):
        i1, j1 = trees[a]
        i2, j2 = trees[b]
        di, dj = i2 - i1, j2 - j1

        # aligned or skews clockwise
        t1 = trees_rev.get((i1 + dj, j1 - di), -1)
        t2 = trees_rev.get((i2 + dj, j2 - di), -1)

        # aligned or skews counterclockwise
        t3 = trees_rev.get((i1 - dj, j1 + di), -1)
        t4 = trees_rev.get((i2 - dj, j2 + di), -1)

        # require the points we find be > b to uniquely identify the square
        if t1 > b and t2 > b:
            squares += 1
            if di == 0:
                aligned_squares += 1
        elif t3 > b and t4 > b:
            squares += 1

# parts 1 and 2
print(aligned_squares)
print(squares)
