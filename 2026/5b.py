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

d = get_data(year = 2026, day = 5)
#d="[9] [*9] [/2] [1->9] [oct] [bksp]"

btns = []

for btn in d.split(' '):
    if parse.search("[{:d}]", btn):
        A, = extract(btn)
        def f(A):
            def f(n):
                if n == "0":
                    return str(A)
                else:
                    return n+str(A)
            return f
        btns.append((btn,f(A)))
    elif parse.search("[*{:d}]", btn):
        A, = extract(btn)
        def f(A):
            def f(n):
                return str(int(n) * A)
            return f
        btns.append((btn, f(A)))
    elif parse.search("[/{:d}]", btn):
        A, = extract(btn)
        def f(A):
            def f(n):
                return str(int(n) // A)
            return f
        btns.append((btn, f(A)))
    elif parse.search("[{:d}->{:d}]", btn):
        A,B = extract(btn)
        def f(A,B):
            def f(n):
                return re.sub(str(A), str(B), n)
            return f
        btns.append((btn, f(A,B)))
    elif btn == "[oct]":
        def f(n):
            return oct(int(n))[2:]
        btns.append((btn, f))
    elif btn == "[bksp]":
        def f(n):
            if len(n) == 1:
                return "0"
            else:
                return n[:-1]
        btns.append((btn, f))
    else:
        WTF()

nums = set()

visited = set()

q = ["0"]

while len(q) > 0:
    num = q.pop()
    if num in visited:
        continue
    print(num)
    visited.add(num)
    for s,op in btns:
        num_n = op(num)
        if len(num_n) > 4:
            continue
        q.append(num_n)

print(sum(int(a) for a in visited))
