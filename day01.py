import sys, collections
    
c = collections.Counter(sys.stdin.read().splitlines())
s = list(sorted((b, int(a)) for a, b in c.items()))
print(s[-1][1]*s[-2][1]*s[-3][1])
print(s[0][1]*s[1][1]*s[2][1])
