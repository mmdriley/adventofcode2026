from collections import Counter

container_ids = []

with open('01.txt') as f:
    for l in f:
        l = l.strip()
        if not l: continue

        container_ids.append(int(l))

# part 1: the three most common

c = Counter(container_ids)

mc = c.most_common()

v1 = 1
for (k, n) in mc[:3]:
    v1 *= k

print(v1)

# part 2: the three least common

v2 = 1
for (k, n) in mc[-3:]:
    v2 *= k

print(v2)
