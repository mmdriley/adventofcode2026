from collections import Counter

with open('02.txt') as f:
    program = f.read().strip()

colors = 'roygbv'
C = len(colors)

# part 1: how far does the program move the robot?

dists: dict[str, int] = {}

for c1 in range(C):
    for c2 in range(C):
        d = (c2 - c1 + C - 1) % C + 1
        dists[colors[c1] + colors[c2]] = d

current = 'r'
dist = 0
for nextcolor in program:
    dist += dists[current + nextcolor]
    current = nextcolor

print(dist)

# part 2: max distance if the program is rearranged?

colors_rev = colors[::-1]

def best_for_current(current: str) -> str:
    ci = colors_rev.index(current)
    return colors_rev[ci:] + colors_rev[:ci]

available = Counter(program)
current = 'r'
dist = 0

while True:
    for c in best_for_current(current):
        if available[c] > 0:
            break
    else:
        break  # done

    available[c] -= 1
    dist += dists[current + c]
    current = c

print(dist)
