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

d = get_data(year = 2025, day = 4)

xd = """..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@."""

rolls = set()

for y,l in enumerate(d.split('\n')):
    for x,c in enumerate(l):
        if c == "@":
            rolls.add((y, x))

movable = 0
while True:
    removed = set()
    for y,x in rolls:
        adjs = 0
        for dy,dx in [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]:
            if (y+dy,x+dx) in rolls:
                adjs += 1
        if adjs < 4:
            removed.add((y,x))
            movable += 1
    if len(removed) == 0:
        break
    rolls.difference_update(removed)

print(movable)
