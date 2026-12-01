with open('1.inp', 'r') as f:
    d = f.read()

pos = 50

cnts = 0
for l in d.split('\n'):
    for _ in range(int(l[1:])):
        if l[0] == 'L':
            pos -= 1
        else:
            pos += 1
        
        pos += 100
        pos %= 100
        
        if pos == 0:
            cnts += 1

print(cnts)