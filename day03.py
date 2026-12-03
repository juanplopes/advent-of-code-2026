import sys

T = sys.stdin.read().splitlines()
P = [(i, j) for i, r in enumerate(T) for j, c in enumerate(r) if c == '#']
S = set(P)

answer1, answer2 = 0, 0
for a, b in P:
    answer1 += sum((a+s, b) in S and (a, b+s) in S and (a+s, b+s) in S 
                   for s in range(1, len(T)))
    answer2 += sum((c - a or d - b) and (c - (d - b), d + (c - a)) in S and (a - (d - b), b + (c - a)) in S
                   for c, d in P)

answer2 //= 4
print(answer1)
print(answer2)