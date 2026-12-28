import dataclasses
import z3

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

s = z3.Solver()

# # step 1: what do 'shovel' and 'x' care about?
# useful = {'SHOVEL', 'X'}
# while True:
#     n = set(useful)
#     for f in facts:
#         match f:
#             case OffsetFact(l1, _, _, l2):
#                 if l1 in useful or l2 in useful:
#                     n.add(l1)
#                     n.add(l2)
#             case BetweenFact(l, b1, b2):
#                 if l in useful or b1 in useful or b2 in useful:
#                     n.add(l)
#                     n.add(b1)
#                     n.add(b2)

#     if len(n) == len(useful):
#         break

#     useful = n

# print(len(useful))

i = 325

for f in facts:
    match f:
        case AtFact(l, xval, yval):
            s.add(z3.Int(l + '_x') == xval)
            s.add(z3.Int(l + '_y') == yval)
        case OffsetFact(l1, dx, dy, l2):
            s.add(z3.Int(l1 + '_x') == dx + z3.Int(l2 + '_x'))
            s.add(z3.Int(l1 + '_y') == dy + z3.Int(l2 + '_y'))
        case BetweenFact(l, b1, b2):
            s.add(z3.Int(l + '_x') * 2 == z3.Int(b1 + '_x') + z3.Int(b2 + '_x'))
            s.add(z3.Int(l + '_y') * 2 == z3.Int(b1 + '_y') + z3.Int(b2 + '_y'))

assert s.check() == z3.sat

print(s.model().eval(z3.Int('SHOVEL_x')))
print(s.model().eval(z3.Int('SHOVEL_y')))

print(s.model().eval(z3.Int('X_x')))
print(s.model().eval(z3.Int('X_y')))
