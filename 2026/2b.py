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

d = get_data(year = 2026, day = 2)

letters = { 'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5 }
dist = 0

hist = { x: 0 for x in letters }

for l in d:
    hist[l] += 1

order = ['r', 'v', 'b', 'g', 'y', 'o']

src = 'r'
# one of my guys has a zero in it and I just don't care to engage my brain
for dst in order:
    while hist[dst]:
        srcn = letters[src]
        dstn = letters[dst]
    
        skipdist = dstn - srcn
        if skipdist <= 0:
            skipdist += 6
    
        dist += skipdist
        hist[dst] -= 1
        src = dst

print(dist)

