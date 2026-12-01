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

ex = """987654321111111
811111111111119
234234234234278
818181911112111"""

nbats = 12

for bank in d.split('\n'):
    jj = 0
    ii = 0
    for bat in range(nbats):
        jj *= 10
        maxi,maxj = 0,0
        for i,j in enumerate(bank[ii:len(bank) - nbats + bat + 1]):
            if int(j) > maxj:
                maxi = i + ii
                maxj = int(j)
        jj += maxj
        print(jj,maxi)
        ii = maxi + 1
    totaljj += jj

print(totaljj)
