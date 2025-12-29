D = open('0').read()

D = D[D.index('eighty-nine puzzles:'):]
D = D[D.index('01:'):]

CHECKSUM = {}
for line in D.splitlines()[:89]:
    id_, hash_ = line.split()
    id_ = id_.removesuffix(':')
    CHECKSUM[int(id_)] = hash_

D = D[D.index('#####'):]
D = D[5:]

D1 = []
for i in range(len(D)):
    if i<=len(D)-1-i:
        D1.append(D[i])
    if i<len(D)-1-i:
        D1.append(D[len(D)-1-i])
    else:
        break
D1 = ''.join(D1)
print(D1,end='')
