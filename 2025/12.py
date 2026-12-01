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

d = get_data(year = 2025, day = 12)

shapes = d.split('\n\n')[:-1]
sizes = d.split('\n\n')[-1]

shapear = {}
for n,sh in enumerate(shapes):
    ls = sh.split('\n')
    sh_ = set()
    for y,l in enumerate(ls[1:]):
        for x,c in enumerate(l):
            if c == '#':
                sh_.add((y, x))
    shapear[n] = sh_

possible = 0
for l in sizes.split('\n'):
    l = extract(l)
    x,y = l[0:2]
    shs = l[2:]
    
    fsz = x*y
    occsz = 0
    for sh,count in enumerate(shs):
        occsz += len(shapear[sh]) * count
    if occsz < fsz:
        print(fsz, occsz)
        possible += 1

print(possible)