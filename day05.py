import sys, itertools

def conv(text):
    if 'o' in text: return lambda x: int(oct(x)[2:])
    elif 'b' in text: return lambda x: int(str(x)[:-1] or '0')
    elif '*' in text: return lambda x: x * int(text[2:-1])
    elif '/' in text: return lambda x: x // int(text[2:-1])
    elif '->' in text: return lambda x: int(str(x).replace(*text.strip('[]').split('->')))
    else: return lambda x: int(str(x) + text.strip('[]'))

B = [conv(t) for t in sys.stdin.read().splitlines()[0].split(' ')]
S, S2, answer = {0}, {0}, [1]
for i in range(1, 1000):
    S |= (S2 := {button(x) for x in S2 for button in B if button(x) < 10000} - S)
    answer.append(sum(S))

print(answer[3])
print(answer[-1])

