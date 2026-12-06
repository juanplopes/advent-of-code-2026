import sys, collections

G = collections.defaultdict(lambda: collections.defaultdict(lambda: 1e10))
for line in sys.stdin.read().splitlines():
    a, b = (x.split(',') for x in line.split('-'))
    for y in b:
        G[a[0]][y], G[y][a[0]] = 1, 1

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
            if all(abs(x-i) + abs(y-j) == dist[k] for k, (x, y) in A.items())]

corners = [bfs(v) for v in G if len(G[v]) == 2]
print(min((max(c[k] for c in corners), k) for k in G)[1])

dist = bfs('2026')
known = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
print(next(f"{i},{j}" for i, j in locate(dist, known)
               if all(locate(c, {**known, '2026': (i, j)}) for c in corners)))

