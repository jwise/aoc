#!/usr/bin/env pypy3

from aocd import get_data

from collections import *
import math
import re, parse,functools, heapq,itertools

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

d = get_data(year = 2024, day = 25)

lox = []
keys = []

for lks in d.split('\n\n'):
    kar = ["" for _ in range(5)]
    for l in lks.split('\n'):
        for n,c in enumerate(l):
            kar[n] += c
    if kar[n][0] == "#":
        kar = [n.index(".")-1 for n in kar]
        lox.append(kar)
    elif kar[n][0] == ".":
        kar = [6-n.index("#") for n in kar]
        keys.append(kar)

ns = 0
for k in keys:
    for l in lox:
        isok = True
        for n in range(5):
            if k[n] + l[n] >= 6:
                isok = False
        if isok:
            ns += 1

print(ns)
#print(keys,lox)