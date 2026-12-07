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

d = get_data(year = 2026, day = 4)
#d = open("/home/joshua/Downloads/input.txt").read()

#d = "rgbrgbrgbr\n?rv\no??v???y\n??bg?v??\n??b?????\n???\nroygbiv"

insns = 0

bc = ''.join(d.split('\n'))

for bc in [bc]:
    for ltst in range(1,len(bc)+1): # that +1 cost me 19 minutes
        reps = len(bc) // ltst + 2
        ok = True
        s = ""
        for ofs in range(ltst):
            wantc = None
            for rep in range(reps):
                try:
                    c = bc[ofs+rep*ltst]
                except IndexError:
                    break
                if c == '?':
                    continue
                if wantc == None:
                    wantc = c
                if c != wantc:
                    ok = False
                    break
            if not ok:
                break
            s += wantc or "?"
        if ok:
            #print("")
            #print(bc)
            match = (s*10)[:len(bc)]
            #print(match)
            #for aa,bb in zip(bc,match):
            #    if aa == "?":
            #        continue
            #    if aa != bb:
            #        ASS()
            #    print(aa,bb)
            #print(s, ltst)
            insns += ltst
            break

print(insns)