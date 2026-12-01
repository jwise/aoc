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

d = get_data(year = 2026, day = 1)

ids = {}

for id in d.split('\n'):
    n = int(id)
    if n not in ids:
        ids[n] = 1
    else:
        ids[n] += 1

counts = [(ids[n], n) for n in ids]
counts.sort()

print(counts)
print(counts[-1][1] * counts[-2][1] * counts[-3][1])
print(counts[0][1] * counts[1][1] * counts[2][1])
