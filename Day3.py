with open('input.in', 'r') as fd:
    lines = [list(x.strip()) for x in fd.readlines()]

def checksquare(lines, startcol, endcol, startrow, endrow):
    return int(lines[startrow][startcol] == '#' 
           and lines[startrow][endcol] == '#' 
           and lines[endrow][startcol] == '#'  
           and lines[endrow][endcol] == '#')


def get_squares(lines):
    maxlen = min(len(lines[0]), len(lines))
    squares = 0
    for side in range(1, maxlen + 1):
        for row in range(0, len(lines) - side):
            for col in range(0, len(lines[0]) - side):
                squares += checksquare(lines, col, col + side, row, row + side) 
    return squares

squares = get_squares(lines)

# part 1: no rotation
print(squares)
