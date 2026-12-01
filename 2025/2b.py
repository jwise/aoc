with open('2.inp', 'r') as f:
    d = f.read()

#d = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"

nfind = 0

for r in d.split(','):
    a,b = r.split('-')
    a = int(a)
    b = int(b)
    print(a,b)
    
    for v in range(a, b+1):
        x = str(v)
        for ll in (1,2,3,4,5,6): # lol
            if len(x) % ll != 0 or len(x) <= ll:
                continue
            div = len(x) // ll
            yes = True
            
            tpat = x[0:ll]
            for nn in range(len(x)//ll):
                
                if tpat != x[nn*ll:nn*ll+ll]:
                    yes = False
                    break
            if yes:
                nfind += v
                break
print(nfind)
