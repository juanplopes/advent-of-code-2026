import sys, heapq, itertools, functools

T = sys.stdin.read().splitlines()
P = {line[6:-2]: (i+2, i+3+len(T[i+2]), len(T[i+2])) 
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

def graph(start, side, B):
    G = {}
    def put(v, u, d): G.setdefault(v, []).append((d, u))
    
    for i in range(0, side):
        for a, port in (('U', ('U', 0, i)), 
                        ('D', ('D', side-1, i)),
                        ('L', ('L', i, 0)), 
                        ('R', ('R', i, side-1))):
            put(('in', a), port, 0)
            put(port, ('out', a), 0)
        
        for j in range(0, side):
            dirs = B[T[start+i][j]]
            if i > 0: put(('U', i, j), ('D', i-1, j), 1)
            if j > 0: put(('L', i, j), ('R', i, j-1), 1)
            if i < side-1: put(('D', i, j), ('U', i+1, j), 1)
            if j < side-1: put(('R', i, j), ('L', i, j+1), 1)
            for ab, d in dirs.items():
                put((ab[0], i, j), (ab[1], i, j), d)
    return G

@functools.cache
def dists(room, level):
    i1, i2, side = P[room]

    if level < 0:
        B = {'#' : {}, '.' : {a+b: 0 for a in 'UDLR' for b in 'UDLR' if a != b}}
        G = graph(i2, side, B)
    else:
        B = {room: dists(room, level-1) for room in P}
        G = graph(i1, side, B)
    D = {a: dijkstra(G, ('in', a)) for a in 'UDLR'}
    return {a+b: D[a][('out', b)] for a in 'UDLR' for b in 'UDLR' if ('out', b) in D[a] and a != b}

print(dists('T', 8)['LR'])
