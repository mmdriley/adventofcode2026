import functools

instrs = {}

with open('07.txt') as f:
    for l in [l.strip() for l in f]:
        if not l:
            continue

        w, rest = l.split(' is ')
        instrs[w] = rest

@functools.cache
def locate(l) -> tuple[int, int]:
    v = instrs[l]
    v2 = v.removeprefix('at ')
    if v2 != v:
        x, y = v2.split(',')
        return int(x), int(y)
    
    v2 = v.removeprefix('between ')
    if v2 != v:
        l1, l2 = v2.split(' and ')
        x1, y1 = locate(l1)
        x2, y2 = locate(l2)
        return ((x1 + x2) // 2), ((y1 + y2) // 2)

    assert v[0] in ('+', '-')
    coords, l2 = v.split(' from ')
    dx, dy = coords.split(',')
    dx, dy = int(dx), int(dy)
    x2, y2 = locate(l2)
    return x2 + dx, y2 + dy

# part 1

print(locate('SHOVEL'))
