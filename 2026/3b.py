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
#d = '#######\n'*7 # should be 196

#d = '#..#..#\n\n\n#..#..#\n\n\n#..#..#' # 6

#d = '..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..'# 6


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
    # dy,dx specifies the point clockwise
    for dy in range(0,max(maxx-x,maxy-y)+1):
        for dx in range(1,max(maxx-x,maxy-y)+1):
            pty,ptx = y+dy,x+dx
            if (pty,ptx) not in trees:
                continue
            
            pty,ptx = pty+dx,ptx-dy
            if (pty,ptx) not in trees:
                continue
            
            pty,ptx = pty-dy,ptx-dx
            if (pty,ptx) not in trees:
                continue
            
            print(y,x,dy,dx)
            nsq += 1

print(nsq)
