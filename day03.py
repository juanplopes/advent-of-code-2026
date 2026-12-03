import sys

P = {(i, j) for i, r in enumerate(sys.stdin.read().splitlines()) for j, c in enumerate(r) if c == '#'}

answer1, answer2 = 0, 0
for a, b in P:
    for c, d in P:
        di, dj = c - a, d - b
        if di <= 0 or (a - dj, b + di) not in P or (c - dj, d + di) not in P: continue
        answer1 += dj == 0
        answer2 += dj >= 0

print(answer1)
print(answer2)