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
    opens = set()
    for y,l in enumerate(rgn.split('\n')):
        for x,c in enumerate(l):
            if c == '#':
                walls.add((y,x))
            elif c == '@':
                robots.add((y,x))
            elif c == 'S':
                dests.add((y,x))
            elif c == '.':
                opens.add((y,x))
            else:
                abort()
    
    print((len(opens)/len(robots))**len(robots))
    nmoves = 0
    
    # construct a mindist map to each dest and use that to order the search
    print("mindist...")
    mindist = {}
    for dy,dx in dests:
        def traverse(dy,dx,d):
            if (dy,dx) in mindist and mindist[(dy,dx)] < d:
                return
            mindist[(dy,dx)] = d
            if (dy-1,dx) not in walls:
                traverse(dy-1,dx,d+1)
            if (dy+1,dx) not in walls:
                traverse(dy+1,dx,d+1)
            if (dy,dx-1) not in walls:
                traverse(dy,dx-1,d+1)
            if (dy,dx+1) not in walls:
                traverse(dy,dx+1,d+1)
        
        traverse(dy,dx,0)
    print("ok")
    
    rposv = tuple(robots)
    visited = set()
    q = []
    def allmd(rposv):
        return max(mindist[rpos] for rpos in rposv)
    heapq.heappush(q, (allmd(rposv), 0, rposv))
    
    maxd = 0

    while True:
        cost, d, rposv = heapq.heappop(q)
        if rposv in visited:
            continue
        visited.add(rposv)
        
        if d > maxd:
            maxd = d
            #print("...",d,len(visited))
        if all(rpos in dests for rpos in rposv):
            print("hooray", d, len(visited))
            return d
        
        def trymove(dy,dx):
            nrposv = tuple((y+dy,x+dx) if (y+dy,x+dx) not in walls else (y,x) for y,x in rposv)
            if nrposv != rposv and nrposv not in visited:
                # libc.a make my handin big...
                #heapq.heappush(q, (d+1, d+1, nrposv))
                heapq.heappush(q, (allmd(nrposv)+d+1, d+1, nrposv))
        
        trymove(-1,0)
        trymove(1,0)
        trymove(0,-1)
        trymove(0,1)

mult = 1
for rgn in d.split("\n\n"):
    mult *= moves(rgn)

print(mult)