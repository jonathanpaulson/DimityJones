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

def decipher1(D):
    D1 = []
    for i in range(len(D)):
        if i<=len(D)-1-i:
            D1.append(D[i])
        if i<len(D)-1-i:
            D1.append(D[len(D)-1-i])
        else:
            break
    D1 = ''.join(D1)
    return D1
D1 = decipher1(D)

def f2(S):
    sentences = S.split('.')
    ret = []
    for sentence in sentences:
        words = sentence.split(' ')
        new_sentence = ' '.join(reversed(words))
        ret.append(new_sentence)
    return '.'.join(ret)
E2 = """
liability of Limitation.risk own my at amusement the enter puzzler"), "the as to referred (hereinafter client the I,
.puzzler the me, befall should that mental, or physical injuries, or damages, loss, any for responsibility no assume amusement the of operators and management The .puzzles and blackmail, emotional deception, lights, strobing and/or bright distortions, perceptual challenges, cognitive obstacles, to exposed be may I amusement, the of course the in that acknowledge puzzler, the I, .liability all from amusement the of operators and management the exempt hereby sentence, next the aloud saying by puzzler, the I, .contract verbal this of terms the to agree solemnly and understand hereby "I
.time! fun a puzzler, the me, wish amusement the of operators and management the Finally,   "

"""
assert f2(f2(E2)) == E2

D2 = D1[D1.index('#####'):][5:]
D2 = f2(D2)
print(D2,end='')
