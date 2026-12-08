import sys

T = sys.stdin.read().splitlines()
seed, start, length = T[0][6:], int(T[1][15:]), int(T[2][17:])

def at(i):
    if i < len(seed):
        return seed[i]
    step = int(((8*(i-len(seed))+1)**0.5-1)/2)+1
    k = i - len(seed) - step*(step-1)//2+1
    return at(2*step-k-1)

print(''.join(at(start-1+i) for i in range(length)))
print(''.join(at(100000000000000+start-1+i) for i in range(length)))