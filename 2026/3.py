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

d = get_data(year = 2026, day = 3)

trees = set()

maxy = 0
maxx = 0
for y,l in enumerate(d.split('\n')):
    for x,c in enumerate(l):
        if c == '#':
            trees.add((y,x))
    maxx = x
maxy = y

nsq = 0
for (y,x) in trees:
    # find squares for which this is the upper left corner
    for sz in range(1,min(maxx-x,maxy-y)+1):
        if (y+sz,x) in trees and (y,x+sz) in trees and (y+sz,x+sz) in trees:
            print(y,x,sz)
            nsq += 1

print(nsq)
