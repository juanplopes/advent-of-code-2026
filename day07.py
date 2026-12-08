import sys
from fractions import Fraction as frac

X, Y = [], []

for line in sys.stdin.read().splitlines():
    if 'is at' in line: 
        name, rest = line.split(' is at ')
        x, y = map(int, rest.split(','))
        X.append(({name: frac(1)}, frac(x)))
        Y.append(({name: frac(1)}, frac(y)))
    elif 'is between' in line:
        name, rest = line.split(' is between ')
        a, b = rest.split(' and ')
        X.append(({name: frac(2), a: frac(-1), b: frac(-1)}, frac(0)))
        Y.append(({name: frac(2), a: frac(-1), b: frac(-1)}, frac(0)))
    else:
        name, rest = line.split(' is ')
        dx, dy = map(int, rest.split(' from ')[0].split(','))
        ref = rest.split(' from ')[1]
        X.append(({name: frac(1), ref: frac(-1)}, frac(dx)))
        Y.append(({name: frac(1), ref: frac(-1)}, frac(dy)))

def solve(E):
    for i, (row, rhs) in enumerate(E):
        name, value = next(iter(row.items()))
        row, rhs = {n: x / value for n, x in row.items()}, rhs / value
        E[i] = row, rhs
        for j, (row2, rhs2) in enumerate(E):
            if j != i and name in row2:
                value2 = row2[name]
                row2 = {n: row2.get(n, 0) - value2 * row.get(n, 0) for n in row2.keys() | row.keys()}
                E[j] = {n: x for n, x in row2.items() if x}, rhs2 - value2 * rhs
    return {n: rhs for row, rhs in E for n in row}

RX, RY = solve(X), solve(Y)
print(f"{RX['SHOVEL']},{RY['SHOVEL']}")
print(f"{RX['X']},{RY['X']}")