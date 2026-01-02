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

def f3(S):
    words = S.split(' ')
    ret = []
    for word in words:
        ret.append(''.join(reversed(word)))
    return ' '.join(ret)

E3 = """
roF siht ,eno uoy lliw ton deen ot redisnoc ,secnetnes tub ylno .sdrow sihT emit ll'ew ylpmis enifed a drow sa revetahw sretcarahc llaf neewteb owt ,secaps ro neewteb a ecaps dna eht trats ro dne fo eht .txetrehpic nI( eht suoiverp ,ecnetnes rof ,elpmaxe ,"ll'ew" ,",secaps" dna ".txetrehpic" -- htiw eht noitautcnup skram -- dluow hcae eb deredisnoc eno ).drow dnA( eton taht ni TAHT ,ecnetnes eht elbuod noitatouq skram emoceb trap fo eht sdrow er'yeht ,gnithgilhgih )!oot ,oS ot peek ,gnidaer tsuj od ro( odnu -- ti stnuoma ot eht emas )!gniht ot eht tser fo eht txetrehpic tahw sah neeb enod ot siht s'hpargarap .sdrow
""".strip()
assert f3(f3(E3)) == E3

D3 = D2[D2.index('#####'):][5:]
D3 = f3(D3)

# 4
hint_key = ([8, 7, 6, 5, 4, 3, 2], 8)
hint = """
n ytimiDq dekoolsc niagavlluferaeve ta ywmoc yrek tnenopw eht foqlebroodwlzzup lw ehT .eisnottubjesmeht aew sevldfinu erjb ylmroga ;knaly ehs llhof wenkkatrec rj saw nimht tahtjrew erenthgie eleht fo l ehT .mg euqalpkis diasvot ylpmp emoc" c -- "niieht tubww rood bkcol saehgit de
f sA .tolnO" rogifsim yfdeen stp"ylppa leW ... tahw ,llda saw tutifsim x tahW ?wid erehrif t'ndt?
""".strip()

def f4(S,key_blocksize):
    key,blocksize = key_blocksize
    key = [x-1 for x in key]
    ret = []
    for i in range(0, len(S), blocksize):
        if i+blocksize-1<len(S):
            for j in key:
                if i+j<len(S):
                    ret.append(S[i+j])
        else:
            ret.extend(S[i:])
    return ''.join(ret)
assert f4(hint, hint_key) == 'Dimity looked again carefully at every component of the doorbell puzzle. The buttons themselves were uniformly blank; all she knew for certain was that there were eight of them. The plaque said simply to "come in" -- but the door was locked tight. As for "Only misfits need apply" ... Well, what was a misfit? What here didn\'t fit?'

hint2 = """
hzag reHhtfird epnwod dezeht ot xm rood at.
""".strip()
assert f4(hint2, hint_key) == 'Her gaze drifted down to the door mat.'

D4 = D3[D3.index('#####'):][5:]
f4_key = ([3,2,1,7,6,5],8)
D4 = f4(D4,f4_key)
#print(D4,end='')
