import dataclasses
import functools

@dataclasses.dataclass
class AtFact:
    # e.g.
    # HWBB is at 21884,17715

    label: str  # HWBB

    x: int  # 21884
    y: int  # 17715


@dataclasses.dataclass
class OffsetFact:
    # e.g.
    # PGSJWS is -104,+361 from VCR

    label: str  # PGSJWS

    dx: int  # -104
    dy: int  # +361

    fromlabel: str  # VCR


@dataclasses.dataclass
class BetweenFact:
    # e.g.
    # GCGJR is between DVQWW and BSG

    label: str  # GCGJR

    betweenlabel1: str  # DVQWW
    betweenlabel2: str  # BSG


facts = []


with open('07.txt') as f:
    for l in [l.strip() for l in f]:
        if not l:
            continue

        words = l.split(' ')
        label = words.pop(0)
        assert words.pop(0) == 'is'
        
        if words[0] == 'between':
            words.pop(0)
            assert len(words) == 3
            assert words[1] == 'and'

            facts.append(BetweenFact(label, words[0], words[2]))
        elif words[0] == 'at':
            words.pop(0)
            assert len(words) == 1

            x, y = map(int, words[0].split(','))

            facts.append(AtFact(label, x, y))
        else:
            assert len(words) == 3
            assert words[1] == 'from'

            dx, dy = map(int, words[0].split(','))

            facts.append(OffsetFact(label, dx, dy, words[2]))

known = {}

while True:
    keep = []

    for f in facts:
        match f:
            case AtFact(l, x, y):
                assert l not in known
                known[l] = (x, y)
            case BetweenFact(b, l1, l2):
                if l1 in known and l2 in known:
                    assert b not in known
                    x1, y1 = known[l1]
                    x2, y2 = known[l2]
                    known[b] = (x1 + x2) // 2, (y1 + y2) // 2
                elif b in known and l2 in known:
                    assert l1 not in known
                    xb, yb = known[b]
                    x2, y2 = known[l2]
                    known[l1] = 2*xb - x2, 2*yb - y2
                elif b in known and l1 in known:
                    assert l2 not in known
                    xb, yb = known[b]
                    x1, y1 = known[l1]
                    known[l2] = 2*xb - x1, 2*yb - y1
                else:
                    keep.append(f)
            case OffsetFact(l1, dx, dy, l2):
                if l2 in known:
                    assert l1 not in known
                    x2, y2 = known[l2]
                    known[l1] = x2 + dx, y2 + dy
                elif l1 in known:
                    assert l2 not in known
                    x1, y1 = known[l1]
                    known[l2] = x1 - dx, y1 - dy
                else:
                    keep.append(f)
    
    print(len(keep))
    if len(keep) == len(facts):
        break

    facts = keep

print(known['SHOVEL'])
print(known['X'])