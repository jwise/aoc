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

tiles = [tuple(extract(l)) for l in d.split('\n')]
print(tiles)

maxsz = 0
for x0,y0 in tiles:
    for x1,y1 in tiles:
        sz = (abs(x0-x1)+1) * (abs(y0-y1)+1)
        if sz > maxsz:
            maxsz = sz
print(maxsz)