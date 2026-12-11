import sys, collections
C = collections.Counter(sys.stdin.read().splitlines())
S = sorted((b, int(a)) for a, b in C.items())
print(S[-1][1]*S[-2][1]*S[-3][1])
print(S[0][1]*S[1][1]*S[2][1])
    