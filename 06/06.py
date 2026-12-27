import networkx as nx
import z3

with open('06.txt') as f:
    connections = [l.strip() for l in f if l.strip()]

g = nx.Graph()

for c in connections:
    start, endings = c.split('-')
    start = int(start)

    endings = [int(s) for s in endings.split(',')]

    for e in endings:
        g.add_edge(start, e)

corners = [n for (n, d) in g.degree() if d == 2]

# find side and diagonal
d1 = nx.shortest_path_length(g, corners[0], corners[1])
d2 = nx.shortest_path_length(g, corners[0], corners[2])

if d1 == d2:
    side, diagonal = d1, d1 * 2
else:
    side, diagonal = min(d1, d2), max(d1, d2)

assert side * 2 == diagonal
print(side, diagonal)

g1 = nx.ego_graph(g, corners[0], diagonal/2)
g2 = nx.ego_graph(g, corners[1], diagonal/2)
g3 = nx.ego_graph(g, corners[2], diagonal/2)
g4 = nx.ego_graph(g, corners[3], diagonal/2)

gi = nx.intersection_all([g1, g2, g3, g4])

# part 1

print(gi.nodes)

# part 2

coords = [(47, 30), (29, 59), (56, 35)]

# this shows corners[2] is the origin and its (x, y) sum to 46
for c in corners:
    for j, co in enumerate(coords):
        cx, cy = co
        d = nx.shortest_path_length(g, c, j + 1)
        print(cx + cy - d)

x, y = z3.Ints('x y')
s = z3.Solver()

def z3_abs(x):
    return z3.If(x > 0, x, -x)

x, y = z3.Ints('x y')
s = z3.Solver()

for i, c in enumerate(coords):
    cx, cy = c
    d = nx.shortest_path_length(g, i + 1, 2026)
    s.add(z3_abs(cx - x) + z3_abs(cy - y) == d)

d = nx.shortest_path_length(g, corners[2], 2026)
s.add(x + y - d == 46)

assert s.check() == z3.sat
print(s.model())
