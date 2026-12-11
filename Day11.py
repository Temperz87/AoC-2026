def advance(line: str) -> tuple[str, str]:
    try:
        space = line.index(' ')
    except ValueError:
        return line, ''
    ret = line[:space]
    line = line[space + 1:]
    return ret, line

def getval(token: str, acc) -> int:
    if token == 'acc':
        return acc
    return int(token)

def less(x, y):
    return x < y

def greater(x, y):
    return x > y

def add(x, y):
    return x + y

def sub(x, y):
    return x - y

def doline(line: str, acc: int) -> int:
    line = line[6:]
    lhs, line = advance(line)
    op, line = advance(line)
    rhs, line = advance(line)
    print(f'{lhs}, {op}, {rhs}')
    
    # check condition
    if line != '':
        _, line = advance(line)
        lhscond, line = advance(line)
        cond, line = advance(line)
        rhscond, line = advance(line)
        print(f'\tif {lhscond} {cond} {rhscond}')
        cond = less if cond == '<' else greater
        if not cond(getval(lhscond, acc), getval(rhscond, acc)):
            return acc

    op = add if op == '+' else sub
    return op(getval(lhs, acc), getval(rhs, acc))

        
with open('input.in', 'r') as fd:
    lines = fd.readlines()


# part 1
def part1():
    acc = 2026
    for line in lines:
        acc = doline(line.strip(), acc)

    print(acc)

