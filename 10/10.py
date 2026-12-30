import itertools


def boards(f):
    current = []
    for l in itertools.chain(f, ['']):
        l = l.strip()
        if l:
            current.append(list(l))
        elif len(current) > 0:
            yield current
            current = []


deltas = [(0, -1), (0, 1), (1, 0), (-1, 0)]

def dests(b, c):
    i, j = c
    return [(i+di, j+dj) for di, dj in deltas if b[i+di][j+dj] in ('S', '.', '@')]


InfiniteSentinel = 10 ** 100

def shortest_route(b, r, s):
    seen = set()

    def shortest_route_iter(c, s):
        if c == s:
            return 0
        
        seen.add(c)

        shortest = InfiniteSentinel
        for d in dests(b, c):
            if d in seen:
                continue
            shortest = min(shortest_route_iter(d, s) + 1, shortest)
        
        seen.remove(c)
        return shortest

    return shortest_route_iter(r, s)


def work_board(b):
    robots = []
    shelters = []

    for i, r in enumerate(b):
        for j, c in enumerate(r):
            if c == '@':
                robots.append((i, j))
            elif c == 'S':
                shelters.append((i, j))

    ncommands = 0
    for r, s in zip(robots, shelters):
        # print(r, s)
        n = shortest_route(b, r, s)
        # print(n)
        ncommands += n
    
    return ncommands


ncommandsmul = 1
with open('10.txt') as f:
    for b in boards(f):
        bn = work_board(b)
        print(bn)
        ncommandsmul *= bn

print(ncommandsmul)
