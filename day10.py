import sys, heapq

T = sys.stdin.read().splitlines()
M = {(x, y): [(x+dx, y+dy) if 0 <= x < len(T) and 0 <= y < len(T[x]) and T[x+dx][y+dy] != '#' else (x, y) 
              for dx, dy in [(0,1),(1,0),(0,-1),(-1,0)]]
     for x in range(len(T)) for y in range(len(T[x])) if T[x][y] != '#'}

def find(i, j, c):
    return frozenset((x, y) for x in range(i, j) for y, ch in enumerate(T[x]) if ch == c)

def bfs(S):
    D, Q = {v: 0 for v in S}, set(S)
    for i in range(10000):
        D |= {v: i for v in Q}
        Q = {u for v in Q for u in M[v] if u not in D}
    return D

def astar(R, S, h):
    D, Q = {R: 0}, [(h(R), R)]
    while Q:
        _, V = heapq.heappop(Q)
        if V == S: return D[V]

        for U in (frozenset(u) for u in zip(*(M[p] for p in V))):
            if D[V] + 1 < D.get(U, 1e20):
                D[U] = D[V] + 1
                heapq.heappush(Q, (D[U] + h(U), U))

P = [0] + [i for i, line in enumerate(T) if line.strip() == ''] + [len(T)]

answer1, answer2 = 1, 1
for i, j in zip(P, P[1:]):
    R, S = find(i, j, '@'), find(i, j, 'S')
    D = bfs(S)
    answer1 *= sum(D[r] for r in R)
    answer2 *= astar(R, S, lambda U: max(D[p] for p in U))

print(answer1)
print(answer2)
