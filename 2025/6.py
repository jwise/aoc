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

d = get_data(year = 2025, day = 6)

lines = d.split('\n')
rows = [extract(l) for l in lines[:-1]]
ops = re.findall(r'\S+', lines[-1])

print(rows)
print(ops)

ss = 0
for n,op in enumerate(ops):
    if op == '*':
        s = 1
        for r in rows:
            s *= r[n]
    else:
        s = 0
        for r in rows:
            s += r[n]
    ss += s
print(ss)
