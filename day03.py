import sys

P = {(i, j) for i, r in enumerate(sys.stdin.read().splitlines()) for j, c in enumerate(r) if c == '#'}

answer1, answer2 = 0, 0
for i, j in P:
    for i2, j2 in P:
        di, dj = i2 - i, j2 - j
        if di <= 0 or (i - dj, j + di) not in P or (i2 - dj, j2 + di) not in P: continue
        answer1 += dj == 0
        answer2 += dj >= 0

print(answer1)
print(answer2)