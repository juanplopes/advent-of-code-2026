import sys, heapq, itertools, functools

T = sys.stdin.read().splitlines()
R = {line[6:-2]: (i+2, i+3+len(T[i+2]), len(T[i+2])) 
     for i, line in enumerate(T) if line.startswith('Room')}

def dijkstra(G, s):
    c = itertools.count()
    D, Q = {s: 0}, [(0, next(c), s)]
    while Q:
        _, _, v = heapq.heappop(Q)
        for d, u in G.get(v, ()):
            if D[v] + d < D.get(u, 1e100):
                D[u] = D[v] + d
                heapq.heappush(Q, (D[u], next(c), u))
    return D

def graph(start, side, C):
    G = {}
    def put(v, u, d): G.setdefault(v, []).append((d, u))
    
    for i in range(side):
        for j in range(side):
            for ab, c in C[T[start+i][j]].items():
                put((ab[0], i, j), (ab[1], i, j), c)
            for a, b, ni, nj in (('U', 'D', i-1, j),
                                ('D', 'U', i+1, j),
                                ('L', 'R', i, j-1),
                                ('R', 'L', i, j+1)):
                if 0 <= ni < side and 0 <= nj < side:
                    put((a, i, j), (b, ni, nj), 1)
                else:
                    put(a, (a, i, j), 0)
                    put((a, i, j), a, 0)
    return G

@functools.cache
def dists(room, level):
    i1, i2, side = R[room]

    if level < 0:
        C = {'#' : {}, '.' : {a+b: 0 for a in 'UDLR' for b in 'UDLR' if a != b}}
        G = graph(i2, side, C)
    else:
        C = {room: dists(room, level-1) for room in R}
        G = graph(i1, side, C)
    D = {a: dijkstra(G, a) for a in 'UDLR'}
    return {a+b: D[a][b] for a in 'UDLR' for b in 'UDLR' if b in D[a] and a != b}

print(dists('T', 8)['LR'])
