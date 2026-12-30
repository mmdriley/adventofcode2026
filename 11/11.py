import dataclasses

@dataclasses.dataclass
class AddAction:
    addend: int  # acc = acc + N

@dataclasses.dataclass
class SubAction:
    minuend: int  # acc = N - acc

@dataclasses.dataclass
class Condition:
    lesser: bool  # if True condition is `acc < Y`, else condition is `acc > Y`
    constant: int

@dataclasses.dataclass
class Instr:
    action: AddAction | SubAction
    condition: Condition | None


program = []

with open('11.txt') as f:
    for l in [l.strip() for l in f if l.strip()]:
        tokens = l.split(' ')
        assert tokens.pop(0) == 'acc'
        assert tokens.pop(0) == '='

        if tokens[0] == 'acc' and tokens[1] == '+':
            action = AddAction(int(tokens[2]))
            tokens = tokens[3:]
        elif tokens[1] == '-' and tokens[2] == 'acc':
            action = SubAction(int(tokens[0]))
            tokens = tokens[3:]
        else:
            assert False
        
        condition = None
        if len(tokens) > 0:
            assert len(tokens) == 4

            assert tokens.pop(0) == 'if'
            assert tokens.pop(0) == 'acc'

            is_lesser = tokens.pop(0) == '<'
            constant = int(tokens.pop(0))

            condition = Condition(is_lesser, constant)

        program.append(Instr(action, condition))

acc = 2026

for i in program:
    if i.condition is not None:
        if i.condition.lesser and acc >= i.condition.constant: continue
        if not i.condition.lesser and acc <= i.condition.constant: continue
    
    match i.action:
        case AddAction(n): acc += n
        case SubAction(n): acc = n - acc

print(acc)