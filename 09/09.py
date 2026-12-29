with open('09.txt') as f:
    board = [list(l.strip()) for l in f if l.strip()]

N = len(board)
assert N == len(board[0])

bumper = ['#'] * N
board = [bumper] + board + [bumper]

for l in board:
    l.insert(0, '#')
    l.append('#')

connected_by_offset = {
    (-1, 0):  ['|', 'F', '7'],  # above
    (0, -1):  ['-', 'F', 'L'],  # left
    (0, +1):  ['-', '7', 'J'],  # right
    (+1, 0):  ['|', 'J', 'L'],  # below
}

connector_by_offsets = {
    ((0, +1), (+1, 0)): 'F',
    ((-1, 0), (0, +1)): 'L',
    ((0, -1), (+1, 0)): '7',
    ((-1, 0), (0, -1)): 'J',
    ((0, -1), (0, +1)): '-',
    ((-1, 0), (+1, 0)): '|',
}

cvals = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

for o1, o2 in connector_by_offsets:
    assert o1 < o2

def bstring():
    for l in board[1:-1]:
        print(''.join(l[1:-1]))

def bval():
    val = 0
    for i, l in enumerate(board[1:-1]):
        for j, c in enumerate(l[1:-1]):
            if c in cvals:
                val += (i + 1 + j*1000) * cvals[c]
    
    return val

while True:
    changed = False

    for i in range(1, N + 2):
        for j in range(1, N + 2):
            c = board[i][j]
            if c != '.':
                continue

            connected = []
            possible = []

            for offset, connchars in connected_by_offset.items():
                di, dj = offset
                c = board[i+di][j+dj]
                if c == '.':
                    possible.append(offset)
                elif c in connchars:
                    connected.append(offset)

            # print(i, j, len(connected), len(possible))

            assert len(connected) <= 2
            assert len(possible) + len(connected) >= 2

            if len(connected) < 2 and len(possible) + len(connected) > 2:
                continue  # ambiguous

            # take two already-connected offets if available, otherwise fill from possible
            alloffsets = connected + possible

            o1, o2 = alloffsets[:2]
            if o1 > o2:
                o1, o2 = o2, o1
            connchar = connector_by_offsets[(o1, o2)]

            board[i][j] = connchar
            changed = True

    if not changed:
        break

bstring()
print(bval())