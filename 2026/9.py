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

d = get_data(year = 2026, day = 9)
dx1 = """...#..
......
F...F.
L..7..
......
...#.."""
dx2 = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""

#d = dx2

# strategy: iterate until we hit a fixed point

MAYBE_V = 1
MAYBE_H = 2
MAYBE_F = 4
MAYBE_7 = 8
MAYBE_L = 16
MAYBE_J = 32
STARTING = MAYBE_V | MAYBE_H | MAYBE_F | MAYBE_7 | MAYBE_L | MAYBE_J

grid = {}
for y,s in enumerate(d.split('\n')):
    for x,c in enumerate(s):
        if c == '|':
            c = MAYBE_V
        elif c == '-':
            c = MAYBE_H
        elif c == 'F':
            c = MAYBE_F
        elif c == '7':
            c = MAYBE_7
        elif c == 'L':
            c = MAYBE_L
        elif c == 'J':
            c = MAYBE_J
        elif c == '#':
            c = 0
        elif c == '.':
            c = STARTING
        else:
            assert False,c
        grid[(y,x)] = c
maxy = len(d.split('\n')) - 1
maxx = len(d.split('\n')[0]) - 1

def pr_grid(grid):
    s = ''
    for y in range(maxy+1):
        for x in range(maxx+1):
            c = grid[(y,x)]
            if c == MAYBE_V:
                c = '|'
            elif c == MAYBE_H:
                c = '-'
            elif c == MAYBE_F:
                c = 'F'
            elif c == MAYBE_7:
                c = '7'
            elif c == MAYBE_L:
                c = 'L'
            elif c == MAYBE_J:
                c = 'J'
            elif c == 0:
                c = '#'
            else:
                c = '.'
            s += c
        s += '\n'
    return s

class Unsat(Exception):
    pass

def score(grid):
    tscore = 0
    for (y,x),c in grid.items():
        score = 0
        if c == MAYBE_V:
            score = 2
        elif c == MAYBE_H:
            score = 3
        elif c == MAYBE_F:
            score = 5
        elif c == MAYBE_7:
            score = 7
        elif c == MAYBE_L:
            score = 11
        elif c == MAYBE_J:
            score = 13
        score *= (1 + y + x * 1000)
        tscore += score
    return tscore

class Grid:
    def __init__(self, d):
        if type(d) == bytearray:
            self.d = d
        else:
            ar = []
            for y in range(maxy+1):
                for x in range(maxx+1):
                    ar.append(d[(y,x)])
            self.d = bytearray(ar)
    
    def __hash__(self):
        return hash(bytes(self.d))
    
    def __getitem__(self, k):
        y,x = k
        return self.d[y*(maxx+1) + x]
    
    def items(self):
        for y in range(maxy+1):
            for x in range(maxx+1):
                yield ((y,x),self.d[y*(maxx+1)+x])
    
    def __setitem__(self, k, v):
        y,x = k
        self.d[y*(maxx+1) + x] = v
    
    def copy(self):
        return Grid(self.d.copy())

from frozendict import *
grid = Grid(grid)

@functools.cache
def it_grid(grid):
    def get(y,x):
        if y < 0 or y > maxy:
            return 0
        if x < 0 or x > maxx:
            return 0
        return grid[(y,x)]
    
    grid = grid.copy()
    
    for y in range(maxy + 1):
        for x in range(maxx + 1):
            c = grid[(y,x)]
            if c == 0:
                continue
            def must_or_cannot(known,m_from,m_to):
                nonlocal c
                if (known & m_from) == 0: # cannot enter m_to from known
                    c &= ~m_to
                elif (known & m_from) == known: # must enter m_to from known
                    c &= m_to
            must_or_cannot(get(y,x-1), MAYBE_H|MAYBE_F|MAYBE_L, MAYBE_H|MAYBE_J|MAYBE_7) # - from left, - into here
            must_or_cannot(get(y,x+1), MAYBE_H|MAYBE_7|MAYBE_J, MAYBE_H|MAYBE_F|MAYBE_L) # - from right, - into here
            must_or_cannot(get(y-1,x), MAYBE_V|MAYBE_7|MAYBE_F, MAYBE_V|MAYBE_L|MAYBE_J)
            must_or_cannot(get(y+1,x), MAYBE_V|MAYBE_J|MAYBE_L, MAYBE_V|MAYBE_7|MAYBE_F)
            if c == 0:
                raise Unsat
            grid[(y,x)] = c
    return grid

# recursive, so zrzbvmrization can be useful
# except we cannot zrzbvmrize because grid is a dict for now.  B|
#@functools.cache
def fill(grid):
    ogrid = grid
    #print(pr_grid(grid))
    grid = it_grid(grid)
    
    if grid.d != ogrid.d:
        return fill(grid)
    else:
        return grid


grid = fill(grid)
print(score(grid))

### BELOW, PART 2

def dirs(q,a,b):
    if q == a:
        return b
    else:
        return a

grids = 0

# evaluate a grid configuration as either being complete (i.e., there is a
# subcircuit, it is complete, and it spans all of the populated cells), or
# as being incomplete but plausible (there are only incomplete subcircuits,
# but there are no complete subcircuits that span too few cells), or as
# being bad (there is at least one subcircuit in there that does not fully
# span)
def try_grid(grid):
    global grids
    grids += 1
    
    populated = {(y,x) for ((y,x),c) in grid.items() if c != 0}
    
    def trace(sy,sx):
        touched = []
        
        # set a previous position arbitrarily, and trace through the circuit
        if grid[(sy,sx)] & (MAYBE_V|MAYBE_7|MAYBE_F):
            py,px = sy+1,sx
        elif grid[(sy,sx)] & (MAYBE_H|MAYBE_L):
            py,px = sy,sx+1
        elif grid[(sy,sx)] & MAYBE_J:
            py,px = sy,sx-1
        else:
            assert False
        y,x = sy,sx
        first = True
    
        while (y,x) != (sy,sx) or first:
            first = False
            
            if grid[(y,x)] == MAYBE_H:
                ny,nx = dirs((py,px),(y,x+1),(y,x-1))
            elif grid[(y,x)] == MAYBE_V:
                ny,nx = dirs((py,px),(y-1,x),(y+1,x))
            elif grid[(y,x)] == MAYBE_7:
                ny,nx = dirs((py,px),(y,x-1),(y+1,x))
            elif grid[(y,x)] == MAYBE_J:
                ny,nx = dirs((py,px),(y,x-1),(y-1,x))
            elif grid[(y,x)] == MAYBE_F:
                ny,nx = dirs((py,px),(y,x+1),(y+1,x))
            elif grid[(y,x)] == MAYBE_L:
                ny,nx = dirs((py,px),(y,x+1),(y-1,x))
            else:
                # this does not form a complete circuit yet
                return False,touched
                
            y,x,py,px = ny,nx,y,x
            touched.append((y,x))
        return True,touched
    
    # determine if there are any subcircuits that are complete, but do not
    # span the entire population; if so, prune
    wantlen = len(populated)
    subckts = 0
    while len(populated):
        ty,tx = populated.pop()
        
        # I optimized the absolute bejesus out of this pruning code for the
        # better part of 75 minutes, only to find that the line below was,
        # like, trace(0,0), not trace(ty,tx).  fuck me
        complete,touched = trace(ty,tx)
        
        if complete:
            if len(touched) == wantlen:
                print("HOORAY", score(grid))
                return True
            else:
                print("PRUNE: SUBCIRCUIT SUCKS")
                raise Unsat
        else:
            # not sure yet
            populated.difference_update(touched)
            subckts += 1
    print(f"did see {subckts} subckts")
    
@functools.cache
# given a grid that is not complete, pick the first cell that is not fully
# decided, and try all of the options, and recur for each
def complete(grid):
    grid = fill(grid)
    if try_grid(grid): # we might prune early
        return True
    for (y,x),c in grid.items():
        if c == MAYBE_V or c == MAYBE_H or c == MAYBE_F or c == MAYBE_7 or c == MAYBE_L or c == MAYBE_J or c == 0:
            continue
        def try_step(p):
            if c & p:
                tgrid = grid.copy()
                tgrid[(y,x)] = p
                try:
                    if complete(tgrid):
                        return True
                except Unsat:
                    print("unsat!")
        print("***",y,x,c)
        if try_step(MAYBE_V):
            return True
        if try_step(MAYBE_H):
            return True
        if try_step(MAYBE_F):
            return True
        if try_step(MAYBE_7):
            return True
        if try_step(MAYBE_L):
            return True
        if try_step(MAYBE_J):
            return True
        # we only have to try the first one; the recursive step will go from here
        return

complete(grid)

print(f"evaluated {grids} grids in total")