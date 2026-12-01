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

d = get_data(year = 2025, day = 5)

dx = """3-5
10-14
16-20
12-18

1
5
8
11
17
32"""

print(d)

ingrange,availrange = d.split('\n\n')
ingranges = [tuple(int(k) for k in r.split('-')) for r in ingrange.split('\n')]

sranges = sorted(ingranges)
ingranges = sranges
#ingranges = [parse.search("{:d}-{:d}", r) for r in ingrange.split('\n')]

nfresh = 0
for avail in availrange.split('\n'):
    avail = int(avail)
    isfresh = False
    for a,b in ingranges:
        if avail >= a and avail <= b:
            isfresh = True
    if isfresh:
        nfresh += 1

print(nfresh)