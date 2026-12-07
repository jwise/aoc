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

d = get_data(year = 2026, day = 6)

dd = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

#d = dd

lights = {}
nbrs = {}
unplaced = set()


def mk_light(n):
    if n in lights:
        return lights[n]
    
    lights[n] = (None,None)
    nbrs[n] = set()
    unplaced.add(n)

for lconn in d.split('\n'):
    ln,ls = lconn.split('-')
    ln = int(ln)
    ls = extract(ls)
    
    mk_light(ln)
    for conn in ls:
        mk_light(conn)
        nbrs[ln].add(conn)
        nbrs[conn].add(ln)
#    print(ln, ls)

sidelen = int(len(lights)**0.5)
#print(len(lights))

# fnbrs
corners = []
for la in lights:
    if len(nbrs[la]) == 2:
        corners.append(la)

# place the first corner and define an orientation
rlights = {}
lights[corners[0]] = (0,0)
rlights[(0,0)] = corners[0]
unplaced.remove(corners[0])

# place linear along X or Y
def place_linear(l,x,y,dx,dy):
    if lights[l] != (None,None):
        # we just came from there
        return
    unplaced.remove(l)
    lights[l] = (x,y)
    rlights[(x,y)] = l
    if len(nbrs[l]) == 2:
        # we have reached another corner.  but no problem, we keep placing
        # clockwise
        if (dx,dy) == (1,0):
            (dx,dy) = (0,1)
        elif (dx,dy) == (0,1):
            (dx,dy) = (-1,0)
        elif (dx,dy) == (-1,0):
            (dx,dy) = (0,-1)
        else:
            assert False
    for nbr in nbrs[l]:
        if len(nbrs[nbr]) == 4: # inner piece, not ready yet
            continue
        # either the other corner, or a piece along the length
        place_linear(nbr, x+dx, y+dy, dx, dy)
nx, ny = list(nbrs[corners[0]])
place_linear(nx, 1, 0, 1, 0)

# now that the edges are constrained, we can flood place
q = deque(nbrs[nx])
while len(q):
    l = q.popleft()

    if lights[l] != (None,None):
        continue
    
    # we know that at least two diagonal neighbors are placed, and what's
    # between them is already taken
    pnbr1 = None
    pnbr2 = None
    for nbr in nbrs[l]:
        x,y = lights[nbr]
        if (x,y) == (None,None):
            continue
        if not pnbr1:
            pnbr1 = nbr
            pnbr1x,pnbr1y = x,y
        else:
            if x != pnbr1x and y != pnbr1y:
                pnbr2 = nbr
                pnbr2x,pnbr2y = x,y
    if not pnbr2:
        # not enough to place yet
        continue
    if (pnbr1x,pnbr2y) in rlights:
        assert (pnbr2x,pnbr1y) not in rlights
        x,y = pnbr2x,pnbr1y
    else:
        assert (pnbr1x,pnbr2y) not in rlights
        x,y = pnbr1x,pnbr2y
    lights[l] = (x,y)
    rlights[(x,y)] = l
    
    for nbr in nbrs[l]:
        q.append(nbr)

#print(lights)

xctr = (sidelen) // 2
yctr = (sidelen) // 2
#print(yctr, xctr)

print(rlights[xctr,yctr])

# sometimes five minutes of a sat solver can save ten minutes of thought
s = Solver()
xpose,flipx,flipy = Bools("xpose flipx flipy")
xofs,yofs = Ints("xofs yofs")

def mkpos(x,y):
    x,y = If(xpose,y,x), If(xpose,x,y)
    x = If(flipx,-x,x)
    y = If(flipy,-y,y)
    x = x + xofs
    y = y + yofs
    return x,y

def putat(l,x,y):
    lx,ly = mkpos(*lights[l])
    s.add(lx == x, ly == y)

rx,ry = Ints("rx ry")

if d == dd:
    putat(1, 11, 20)
    putat(2, 10, 22)
    putat(3, 12, 20)

    putat(7, rx, ry)
else:
    putat(1, 47, 30)
    putat(2, 29, 59)
    putat(3, 56, 35)

    putat(2026, rx, ry)

print(s.check())
m = s.model()
print(f"{m[rx]},{m[ry]}")