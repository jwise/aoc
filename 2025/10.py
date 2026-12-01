#!/usr/bin/env pypy3

from aocd import get_data

from collections import *
import math
import re, parse,functools, heapq
from z3 import *

# re.findall(pattern, string, flags)   r'\s'
# re.sub(r'<b>(.*?)</b>', r'\1', str)
# parse.search("age: {:d}\n", "Name: foo\nage: 35\nColor: red")[0] -> 35
# have you considered: split('\n\n')?
# have you considered: the walrus operator?
# have you considered: a tactical nuke on an ant?
# have you considered: 

def extract(s):
    return [int(x) for x in re.findall(r'(-?\d+).?', s)]

d = get_data(year = 2025, day = 10)

dx = """[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}"""

#d = dx
tsum = 0
for l in d.split('\n'):
    fields = l.split(' ')
    want = [x == '#' for x in fields[0][1:-1]]
    btns = [extract(b) for b in fields[1:-1]]
    joltage = extract(fields[-1])
    
    s = Optimize()
    s_btns = [Bool(f'button_{n}') for n in range(len(btns))]
    s_lights = [False for _ in want]
    s_nbtns = 0
    for btn,btnlights in enumerate(btns):
        s_nbtns = If(s_btns[btn], s_nbtns + 1, s_nbtns)
        for light in btnlights:
            s_lights[light] = If(s_btns[btn], Not(s_lights[light]), s_lights[light])
    for l,w in zip(s_lights, want):
        s.add(l == w)
    h = s.minimize(s_nbtns)
    print(s.check())
    m = s.model()
    
    tsum += sum(1 if m[n] else 0 for n in s_btns)
    
    print(want, btns)

print(tsum)