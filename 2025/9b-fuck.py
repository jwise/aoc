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

def is_inside(x, y):
    # even-odd count, and we go upwards.  we only need to see how many
    # horizontal lines we cross, since each vertical line has a horizontal
    # line for entry and exit.  for simplicity, this only works on points
    # that are not on a line
    counts = 0
    for yp,(x0,x1) in lines_horiz:
        if yp < y and x >= x0 and x <= x1:
            counts += 1
    return (counts % 2) == 1
    

def is_contained_v(x, y0, y1):
    # A vertical line on x = x, from y0 to y1.
    #print(f"is_contained_v({x}, {y0}, {y1})")

    # If we cross *any* horizontal line, we are uncontained.  But if we are
    # *on* the horizontal line it is ok.
    for y,(x0,x1) in lines_horiz:
        if y > y0 and y < y1 and x > x0 and x < x1:
            #print(f"crossed horizontal line {x0}->{x1},{y}")
            return False
    
    # If we are collinear with a vertical line, and we are fully outside of
    # it, that's ok.  If we are fully contained, that's ok too.  If we're
    # partially contained, it isn't...
    for xp,(y0p,y1p) in lines_vert:
        if xp != x: # not collinear
            continue
        if y1 < y0p: # not contained at all, off to the top
            continue
        if y0 > y1p: # not contained at all, off to the bottom
            continue
        if y0 < y0p: # uncontained, off to the top
            if not is_inside(x, y0p-1):
                return False
        if y1 > y1p: # uncontained, off to the bottom
            if not is_inside(x, y0p+1):
                return False
        # either fully contained or both sides are safe
    
    return True

#### COPY AND PASTE THE ABOVE

def is_contained_h(y, x0, x1):
    # A vertical line on y = y, from x0 to x1.
    #print(f"is_contained_h({x0}->{x1},{y})")

    # If we cross *anx* horixontal line, we are uncontained.  But if we are
    # *on* the horixontal line it is ok.
    for x,(y0,y1) in lines_vert:
        if x < x0 or x > x1: # vertical line does not intersect
            continue
        if y > y0 and y < y1:
            #print(f"crossed vertical line {x},{y0}->{y1}")
            return False
    
    # If we are collinear with a vertical line, and we are fullx outside of
    # it, that's ok.  If we are fullx contained, that's ok too.  If we're
    # partiallx contained, it isn't...
    for yp,(x0p,x1p) in lines_horiz:
        if yp != y: # not collinear
            continue
        if x1 < x0p: # not contained at all, off to the top
            continue
        if x0 > x1p: # not contained at all, off to the bottom
            continue
        if x0 < x0p: # uncontained, off to the top
            if not is_inside(x0p-1, y):
                return False
        if x1 > x1p: # uncontained, off to the bottom
            if not is_inside(x1p+1, y):
                return False
        # either fully contained or both sides are safe
    
    return True


####


maxsz = 0
for x0,y0 in tiles:
    for x1,y1 in tiles:
        # If it doesn't have an interior, it probably isn't the largest -- and we will check against the interior.
        is_contained = [
            is_contained_v(x0, min(y0, y1), max(y0, y1)),
            is_contained_v(x1, min(y0, y1), max(y0, y1)),
            is_contained_h(y0, min(x0, x1), max(x0, x1)),
            is_contained_h(y1, min(x0, x1), max(x0, x1))
        ]
        #print(f"({x0},{y0}) -> ({x1},{y1}): {is_contained}")
        sz = (abs(x0-x1)+1) * (abs(y0-y1)+1)
        if sz > maxsz and all(is_contained):
            maxsz = sz
print(maxsz)