# not genericizing this one for the input, sorry


def in_one(n: int) -> set[int]:
    r: set[int] = set()

    # [1->9] [5] [/3] [0->1] [oct] [9] [*7] [bksp] [*9]
    r.add(int(str(n).replace('1', '9')))
    r.add(int(str(n) + '5'))
    r.add(n // 3)
    r.add(int(str(n).replace('0', '1')))
    r.add(int(oct(n)[2:]))
    r.add(int(str(n) + '9'))
    r.add(n * 7)
    r.add(n // 10)
    r.add(n * 9)

    return r

# part 1

def in_k(k: int) -> set[int]:
    assert k >= 0

    ns = {0}

    for i in range(k):
        ns2 = set()
        for n in ns:
            ns2 |= in_one(n)
        ns = ns2
    
    return ns

print(sum(in_k(3)))

# part 2

def in_any() -> set[int]:
    ns = {0}

    while True:
        ns2 = set()
        for n in ns:
            ns2 |= in_one(n)
        ns2 = {n for n in ns2 if n < 10000}

        if ns == ns2:
            return ns2

        ns = ns2

print(sum(in_any()))
