import sys

T = sys.stdin.read().splitlines()
seed, start, length = T[0][6:], int(T[1][15:]), int(T[2][17:])

def at(i):
    while (k := i - len(seed)) >= 0:
        step = int(((8*k+1)**0.5-1)/2)+1
        i = step*(step+3)//2-2-k
    return seed[i]
print(''.join(at(start-1+i) for i in range(length)))
print(''.join(at(100000000000000+start-1+i) for i in range(length)))