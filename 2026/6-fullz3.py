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

d = get_data(year = 2026, day = 6)
#d="[9] [*9] [/2] [1->9] [oct] [bksp]"

dd = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

#d = dd

lights = {}

s = Solver()

nl = len(d.split('\n'))
print(nl)

def mk_light(n):
    if n in lights:
        return
    lx = Int(f"x_{n}")
    ly = Int(f"y_{n}")
    
    lights[n] = (lx,ly,set())

for lconn in d.split('\n'):
    ln,ls = lconn.split('-')
    ln = int(ln)
    ls = extract(ls)
    
    mk_light(ln)
    for conn in ls:
        mk_light(conn)
        s.add(Or(And(lights[ln][0] == lights[conn][0], Or(lights[ln][1] == lights[conn][1] - 1, lights[ln][1] == lights[conn][1] + 1)),
                 And(lights[ln][1] == lights[conn][1], Or(lights[ln][0] == lights[conn][0] - 1, lights[ln][0] == lights[conn][0] + 1))))
        lights[ln][2].add(conn)
        lights[conn][2].add(ln)
    print(ln, ls)

sidelen = int(len(lights)**0.5)
print(len(lights))

# lmao this takes forever, don't do this
#print("uniqueness...")
#for la in lights:
#    print(la)
#    s.add(And(lights[la][0] >= 0, lights[la][0] < sidelen, lights[la][1] >= 0, lights[la][1] < sidelen))
#    for lb in lights:
#        if la >= lb:
#            continue
#        s.add(Not(And(lights[la][0] == lights[lb][0], lights[la][1] == lights[lb][1])))

corners = set()
for la in lights:
    if len(lights[la][2]) == 2:
        corners.add(la)

for la in corners:
    s.add(Or(lights[la][0] == 0, lights[la][0] == sidelen - 1))
    s.add(Or(lights[la][1] == 0, lights[la][1] == sidelen - 1))
    for lb in corners:
        if la >= lb:
            continue
        s.add(Not(And(lights[la][0] == lights[lb][0], lights[la][1] == lights[lb][1])))
    
print(s)

print("check...")
print(s.check())
m = s.model()

print(m)

minx,maxx = 0,0
miny,maxy = 0,0
for l in lights:
    x = int(m[lights[l][0]].as_long())
    y = int(m[lights[l][1]].as_long())
    print(l,x,y)
    minx = min(minx,x)
    maxx = max(maxx,x)
    miny = min(miny,y)
    maxy = max(maxy,y)

xctr = (minx + maxx) // 2
yctr = (miny + maxy) // 2
print(yctr, xctr)

for l in lights:
    x = int(m[lights[l][0]].as_long())
    y = int(m[lights[l][1]].as_long())
    print(l,x,y,xctr,yctr)
    if x == int(xctr) and y == int(yctr):
        print(" *** " , l)
        break
    