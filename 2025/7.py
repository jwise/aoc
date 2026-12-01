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

d = get_data(year = 2025, day = 7)

xd = """.......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
..............."""

start = None
splits = set()

for y,l in enumerate(d.split('\n')):
    for x,c in enumerate(l):
        if c == 'S':
            assert start is None
            start = (y, x)
        elif c == '^':
            splits.add((y, x))
        else:
            assert c == '.'

assert start is not None

maxy = y
beams = {start[1]}
nsplits = 0

for y in range(start[0], maxy+1):
    nbeams = set()
    for beamx in beams:
        if (y, beamx) in splits:
            nsplits += 1
            nbeams.add(beamx - 1)
            nbeams.add(beamx + 1)
        else:
            nbeams.add(beamx)
    beams = nbeams

print(nsplits)
