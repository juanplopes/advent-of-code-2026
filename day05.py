import sys, itertools

def conv(text):
    if text[0] == 'o': return lambda x: int(oct(x)[2:])
    elif text[0] == 'b': return lambda x: int(str(x)[:-1] or '0')
    elif text[0] == '*': return lambda x: x * int(text[1:])
    elif text[0] == '/': return lambda x: x // int(text[1:])
    elif '->' in text: return lambda x: int(str(x).replace(*text.split('->')))
    else: return lambda x: int(str(x) + text)

T = [conv(t.strip('[]')) for t in sys.stdin.read().splitlines()[0].split(' ')]

def solve(T, limit):
    A, B = {0}, {0}
    for i in range(limit):
        B = {button(x) for button in T for x in B if button(x) < 10000} - A
        A |= B
    return sum(A)

print(solve(T, 3))
print(solve(T, 10000))
