#!/usr/bin/env pypy3

from aocd import get_data

from collections import *
import math
import re, parse,functools, heapq

# re.findall(pattern, string, flags)   r'\s'
# re.sub(r'<b>(.*?)</b>', r'\1', str)
# parse.search("age: {:d}\n", "Name: foo\nage: 35\nColor: red")[0] -> 35
# have you considered: split('\n\n')?
# have you considered: the walrus operator?
# have you considered: a tactical nuke on an ant?
# have you considered: 

def extract(s):
    return [int(x) for x in re.findall(r'(-?\d+).?', s)]

d = get_data(year = 2025, day = 9)

dx = """7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3"""

#d = dx

tiles = [tuple(extract(l)) for l in d.split('\n')]

lines_horiz = []
lines_vert = []

for (x0, y0), (x1, y1) in zip(tiles[0:], tiles[1:] + tiles[:1]):
    if y0 == y1:
        lines_horiz.append((y0, (min(x0, x1), max(x0, x1))))
    else:
        assert x0 == x1
        lines_vert.append((x0, (min(y0, y1), max(y0, y1))))

print(lines_vert, lines_horiz)

def nonintersects_v(x, y0, y1):
    for y,(x0,x1) in lines_horiz:
        if y >= y0 and y <= y1 and x > x0 and x < x1:
            return False
    
    for xp,(y0p,y1p) in lines_vert:
        if xp != x:
            continue
        if y0 >= y0p and y0 <= y1p:
            return False
        if y1 >= y0p and y1 <= y1p:
            return False
    
    return True

def nonintersects_h(y, x0, x1):
    for x,(y0,y1) in lines_vert:
        if x >= x0 and x <= x1 and y > y0 and y < y1:
            return False
    
    for yp,(x0p,x1p) in lines_horiz:
        if yp != y:
            continue
        if x0 >= x0p and x0 <= x1p:
            return False
        if x1 >= x0p and x1 <= x1p:
            return False
    
    return True


maxsz = 0
for x0,y0 in tiles:
    for x1,y1 in tiles:
        # If it doesn't have an interior, it probably isn't the largest --
        # and we will check against the interior.
        if abs(x0-x1) < 2 or abs(y0-y1) < 2:
            continue
        
        nonintersects = [
            nonintersects_v(min(x0, x1)+1, min(y0, y1)+1, max(y0, y1)-1),
            nonintersects_v(max(x0, x1)-1, min(y0, y1)+1, max(y0, y1)-1),
            nonintersects_h(min(y0, y1)+1, min(x0, x1)+1, max(x0, x1)-1),
            nonintersects_h(max(y0, y1)-1, min(x0, x1)+1, max(x0, x1)-1)
        ]
        print(f"({x0},{y0}) -> ({x1},{y1}): {nonintersects}")
        sz = (abs(x0-x1)+1) * (abs(y0-y1)+1)
        if sz > maxsz and all(nonintersects):
            maxsz = sz
print(maxsz)