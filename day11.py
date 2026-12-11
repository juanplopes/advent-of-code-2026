import sys

def parse(line):
    parts = line.split()
    return (1 if '+' in parts else -1,
            int(parts[4]) if '+' in parts else int(parts[2]), 
            int(parts[-1])+1 if '>' in parts else -1e100, 
            int(parts[-1]) if '<' in parts else 1e100)

T = [parse(line) for line in sys.stdin.read().splitlines()]

answer1 = 2026
for signal, x, lo, hi in T:
    if lo <= answer1 < hi:
        answer1 = signal * answer1 + x
print(answer1)

answer2 = [(2026, 2027)]
for signal, x, lo, hi in T[::-1]:
    R = [r for a, b in answer2
         for c, d in [(a - x, b - x) if signal == 1 else (x - b + 1, x - a + 1)]
         for r in [(max(c, lo), min(d, hi)), (a, min(b, lo)), (max(a, hi), b)]
         if r[0] < r[1]]
    
    S, E = {a for a, _ in R}, {b for _, b in R}
    answer2 = list(zip(sorted(S - E), sorted(E - S)))

print(sum(b - a for a, b in answer2))
