import sys, collections

G = collections.defaultdict(set)
for line in sys.stdin.read().splitlines():
    a, b = line.split('-')
    for y in b.split(','):
        G[a].add(y)
        G[y].add(a)

def bfs(start):
    D, Q = {start: 0}, [start]
    for v in Q:
        for u in G[v]:
            if u not in D:
                D[u] = D[v] + 1
                Q.append(u)
    return D

def locate(dist, A):
    return [(i, j) for i in range(100) for j in range(100)
            if all(abs(x-i) + abs(y-j) == dist[v] for v, (x, y) in A.items())]

corners = [bfs(v) for v in G if len(G[v]) == 2]
print(min(G, key=lambda v: max(c[v] for c in corners)))

known = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
print(next(f"{i},{j}" for i, j in locate(bfs('2026'), known)
            if all(locate(c, {**known, '2026': (i, j)}) for c in corners)))

