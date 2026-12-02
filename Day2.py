with open('input.in', 'r') as fd:
    line = fd.readline().strip()

def getnext(current: str, target: str) -> int:
    positions = ['r', 'o', 'y', 'g', 'b', 'v', 'r', 'o', 'y', 'g', 'b', 'v']
    if current == target:
        return 6
    c = positions.index(current)
    t = positions[c + 1:].index(target) + c + 1
    return t - c

def partone():
    global line
    distance = 0
    current = 'r'
    for c in line:
        distance += getnext(current, c)
        current = c
    print(distance)

def parttwo():
    rainbow = ['r', 'o', 'y', 'g', 'b', 'v']
    frequencies = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
    current = 0
    distance = 0
    for c in line:
        frequencies[c] += 1
    for _ in range(len(line)):
        for i in range(len(rainbow)):
            considering = (current - i) % len(rainbow)
            consideringchar = rainbow[considering] 
            if frequencies[consideringchar] > 0:
                frequencies[rainbow[considering]] -= 1
                distance += getnext(rainbow[current], consideringchar)
                current = considering
                break
    print(distance)
