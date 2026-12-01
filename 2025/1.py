with open('1.inp', 'r') as f:
    d = f.read()

pos = 50

cnts = 0
for l in d.split('\n'):
    if l[0] == 'L':
        pos = pos - int(l[1:])
    elif l[0] == 'R':
        pos += int(l[1:])
    pos += 100
    pos = pos % 100
    
    if pos == 0:
        cnts += 1

print(cnts)