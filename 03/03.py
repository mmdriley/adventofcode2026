forest = []
with open('03.txt') as f:
    for l in f:
        forest.append(l.strip())

assert len(forest) == len(forest[0])
N = len(forest)

squares = 0

for i in range(N):
    for j in range(N):
        if forest[i][j] != '#':
            continue

        for c in range(1, N):
            if i+c >= N or j+c >= N:
                break
            if forest[i+c][j] == '#' and forest[i][j+c] == '#' and forest[i+c][j+c] == '#':
                squares += 1

print(squares)
