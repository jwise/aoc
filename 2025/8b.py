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

d = get_data(year = 2025, day = 8)

xd = """162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689"""

#d = xd
N_CONNS = 10 if d == xd else 1000

boxes = [tuple(extract(l)) for l in d.split('\n')]

print("parsed")

conns = []
for b0 in boxes:
    for b1 in boxes:
        if b0 >= b1:
            continue
        x0,y0,z0 = b0
        x1,y1,z1 = b1
        dist = ((x0-x1)**2 + (y0-y1)**2 + (z0-z1)**2)
        conns.append((dist, b0, b1))

print("connections built")

conns.sort()
print("connections sorted")

def pr_ckts():
    all_ckts = []
    for box in boxes:
        if box_ckts[box] not in all_ckts:
            all_ckts.append(box_ckts[box])
    
    k = sorted([len(x) for x in all_ckts])
    print(k)
    #print(k[-1] * k[-2] * k[-3])

box_ckts = { box: set([box]) for box in boxes }
conns_made = 0
for d,b0,b1 in conns:
    if box_ckts[b0] == box_ckts[b1]:
        #print("  nop:", b0, b1)
        continue
    #print(b0, b1)
    box_ckts[b0].update(box_ckts[b1])
    for box in box_ckts[b0]:
        box_ckts[box] = box_ckts[b0]
    if len(box_ckts[b0]) == len(boxes):
        x0,y0,z0 = b0
        x1,y1,z1 = b1
        print(x0 * x1)
        break
    #pr_ckts()

