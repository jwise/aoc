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
dx = """svr: aaa bbb
aaa: fft
fft: ccc
bbb: tty
tty: ccc
ccc: ddd eee
ddd: hub
hub: fff
eee: dac
dac: fff
fff: ggg hhh
ggg: out
hhh: out"""

#d = dx

nobes = {}
for l in d.split('\n'):
    nobe,outputs = l.split(': ')
    nobes[nobe] = set(outputs.split(' '))
print(nobes)

@functools.cache
def paths(nobe, seen_fft = False, seen_dac = False):
    if nobe == 'out':
        return 1 if seen_fft and seen_dac else 0
    if nobe == 'fft':
        seen_fft = True
    if nobe == 'dac':
        seen_dac = True
    n = 0
    for outputs in nobes[nobe]:
        n += paths(outputs, seen_fft, seen_dac)
    return n

print(paths('svr'))