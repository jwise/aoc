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

d = get_data(year = 2025, day = 11)

dx = """aaa: you hhh
you: bbb ccc
bbb: ddd eee
ccc: ddd eee fff
ddd: ggg
eee: out
fff: out
ggg: out
hhh: ccc fff iii
iii: out"""
#d = dx

nobes = {}
for l in d.split('\n'):
    nobe,outputs = l.split(': ')
    nobes[nobe] = set(outputs.split(' '))
print(nobes)

def paths(nobe):
    if nobe == 'out':
        return 1
    n = 0
    for outputs in nobes[nobe]:
        n += paths(outputs)
    return n

print(paths('you'))