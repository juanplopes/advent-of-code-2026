import sys, itertools

def conv(text):
    if text[0] == 'o': return lambda x: int(oct(x)[2:])
    elif text[0] == 'b': return lambda x: int(str(x)[:-1] or '0')
    elif text[0] == '*': return lambda x: x * int(text[1:])
    elif text[0] == '/': return lambda x: x // int(text[1:])
    elif '->' in text: return lambda x: int(str(x).replace(*text.split('->')))
    else: return lambda x: int(str(x) + text)

T = [conv(t.strip('[]')) for t in sys.stdin.read().splitlines()[0].split(' ')]
S, S2, answer = {0}, {0}, [1]
for i in range(1, 1000):
    S |= (S2 := {button(x) for x in S2 for button in T if button(x) < 10000} - S)
    answer.append(sum(S))

print(answer[3])
print(answer[-1])

