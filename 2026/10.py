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

d = get_data(year = 2026, day = 10)

dx = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""

#d = dx

def moves(rgn):
    walls = set()
    robots = set()
    dests = set()
    for y,l in enumerate(rgn.split('\n')):
        for x,c in enumerate(l):
            if c == '#':
                walls.add((y,x))
            elif c == '@':
                robots.add((y,x))
            elif c == 'S':
                dests.add((y,x))
            elif c == '.':
                pass
            else:
                abort()
    
    nmoves = 0
    while len(robots):
        slen = {}
        mdlen = 999999
        
        ry,rx = robots.pop()
        def traverse(ry,rx,d):
            nonlocal mdlen
            if (ry,rx) in slen and slen[(ry,rx)] < d:
                return
            slen[(ry,rx)] = d
            if (ry,rx) in dests:
                print('dest', ry, rx, d)
                mdlen = min(mdlen,d)
            if (ry-1,rx) not in walls:
                traverse(ry-1,rx,d+1)
            if (ry+1,rx) not in walls:
                traverse(ry+1,rx,d+1)
            if (ry,rx-1) not in walls:
                traverse(ry,rx-1,d+1)
            if (ry,rx+1) not in walls:
                traverse(ry,rx+1,d+1)
        
        traverse(ry,rx,0)
        
        nmoves += mdlen
        assert(mdlen != 999999)
            
    return nmoves

mult = 1
for rgn in d.split("\n\n"):
    mult *= moves(rgn)

print(mult)