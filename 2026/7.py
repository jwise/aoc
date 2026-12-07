#!/usr/bin/env pypy3

# so this actually DID complete:
#
# ***  596
# real	203m12.484s
#
# but obviously this is goofy and when I have a minute I will do it the
# right way, since I do not care to wait another 3 hours for part 2.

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

d = get_data(year = 2026, day = 7)

locations = {}

s = Solver()

def mk_loc(n):
    if n in locations:
        return locations[n]
    # about 6 minutes of debugging were because of the below being "Int" instead of "Real"
    lx = Real(f"x_{n}")
    ly = Real(f"y_{n}")
    
    locations[n] = (lx,ly,[],[])
    return locations[n]

for line in d.split('\n'):
    toks = line.split(' ')
    
    tx,ty,tterms,tdeps = mk_loc(toks[0])
    
    if toks[1:3] == ['is', 'at']:
        x,y = extract(toks[3])
        tterms.append(tx == x)
        tterms.append(ty == y)
    elif toks[1:3] == ['is', 'between']:
        p1x,p1y,_,p1d = mk_loc(toks[3])
        p2x,p2y,_,p2d = mk_loc(toks[5])
        tdeps.append(toks[3])
        tdeps.append(toks[5])
        tterms.append(tx + tx == p1x + p2x)
        tterms.append(ty + ty == p1y + p2y)
        # about 4 minutes of debugging were because of the below being missing
        p1d.append(toks[0])
        p2d.append(toks[0])
    elif toks[3] == 'from':
        p1x,p1y,_,p1 = mk_loc(toks[4])
        dx,dy = extract(toks[2])
        tterms.append(tx == p1x+dx)
        tterms.append(ty == p1y+dy)
        tdeps.append(toks[4])
        # about 4 minutes of debugging were because of the below being missing
        p1d.append(toks[0])
    else:
        print(toks)
        abort()

# add terms to the model...
print("add terms...")
added = set()
def add_deps(x):
    if x in added:
        return
    added.add(x)
    _,_,terms,deps = mk_loc(x)
    s.add(*terms)
    for d in deps:
        add_deps(d)


add_deps('SHOVEL')
add_deps('X')
print(added)

print("check...")
print(s.check())
m = s.model()

print(f"{m[locations['SHOVEL'][0]]},{m[locations['SHOVEL'][1]]}")
print(f"{m[locations['X'][0]]},{m[locations['X'][1]]}")
