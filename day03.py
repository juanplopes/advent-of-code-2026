import sys

T = sys.stdin.read().splitlines()
def g(i, j):
    return 0<=i<len(T) and 0<=j<len(T[i]) and T[i][j]=='#'

answer1 = 0
for i in range(len(T)):
    for j in range(len(T[i])):
        for s in range(1, len(T)):
            if g(i, j) and g(i,j+s) and g(i+s,j) and g(i+s,j+s):
                answer1 += 1
print(answer1)

answer2 = 0
for i in range(len(T)):
    for j in range(len(T[i])):
        if not g(i, j): continue
        for s1 in range(1, len(T)):
            for s2 in range(len(T)):
                if g(i, j) and g(i+s1, j+s2) and g(i+s1-s2, j+s2+s1) and g(i-s2, j+s1):
                    #print(' >', (i, j, s1, s2))
                    answer2 += 1

print(answer2)

