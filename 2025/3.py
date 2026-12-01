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

d = get_data(year = 2025, day = 3)

totaljj = 0

for bank in d.split('\n'):
    maxi,maxj = 0,0
    for i,j in enumerate(bank[:-1]):
        if int(j) > maxj:
            maxi = i
            maxj = int(j)
    maxj2 = 0
    for j2 in bank[maxi+1:]:
        if int(j2) > maxj2:
            maxj2 = int(j2)
    jj = maxj*10 + maxj2
    totaljj += jj

print(totaljj)
