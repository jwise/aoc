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

#seed,pstart,plen="abcde",60,8

class Extended:
    def __init__(self, s, N):
        self.s = s
        self.N = N
        self.l = len(s) + N
    
    def __len__(self):
        return self.l
    
    def __getitem__(self, k):
        if type(k) == slice:
            return ''.join(self[n] for n in range(k.start, k.stop))
        s = self
        while type(s) != str:
            # guido, I wish you would get over yourself and give me tail call recursion
            s,N = s.s, s.N
            slen = len(s)
            if k >= slen:
                k -= slen
            
                # now return self.s[N-1:N-1+N][::-1][k]
            
                k = N - 1 - k
                k += N - 1
        return s[k]
    
    def __str__(self):
        return ''.join(self[n] for n in range(self.l))

pstart += 100000000000000

pw = seed
N=1
print("...gen...")

# when I wrote this, I was like 'ugh I am going to just have to optimize
# this into a list of tuples or something, construction that many classes is
# going to take forever'.  but pypy3 is fast I guess, this whole thing takes
# 2.9 seconds...

while len(pw) < (pstart+plen):
    pw = Extended(pw, N)
#    print(pw, N)
    N += 1

print(f"(N was {N})")
print("...lut...")
print(pw[pstart-1:pstart+plen-1])
