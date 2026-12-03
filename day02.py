import sys

def solve(program):
    pos, answer = 0, 0

    for instr in program:
        diff = ('roygbv'.index(instr)-pos-1)%6+1
        answer += diff
        pos = (pos+diff)%6
        
    return answer

program = sys.stdin.read().splitlines()[0]
print(solve(program))
print(solve(sorted(program, key='rvbgyo'.index)))
