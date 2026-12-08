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

d = get_data(year = 2026, day = 8)

seed = d.split('\n')[0].split(': ')[1]
pstart = int(d.split('\n')[1].split(': ')[1])
plen = int(d.split('\n')[2].split(': ')[1])

seed,pstart,plen="abcde",60,8

pw = seed
N=1
while len(pw) < (pstart+plen):
    pw += pw[N-1:N-1+N][::-1]
    print(pw,N)
    N += 1

print(pw[pstart-1:pstart+plen-1])
