import sys

def solve(line):
    for i in range(1, len(line)+1):
        if all(len(set(line[j::i]) - {'?'}) <= 1 for j in range(i)):
            return i

T = sys.stdin.read().splitlines()
print(sum(solve(x) for x in T))
print(solve(''.join(T)))
