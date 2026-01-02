#!/usr/bin/python3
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

def advance(S):
    return S[S.index('#####'):][5:]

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

def f4(S,key_blocksize):
    n = len(S)
    key,blocksize = key_blocksize
    key = [x-1 for x in key]
    ret = []
    for i in range(0, n, blocksize):
        if i+blocksize-1<n:
            for j in key:
                if i+j<n:
                    ret.append(S[i+j])
        else:
            ret.extend(S[i:])
    return ''.join(ret)

D4 = D3[D3.index('#####'):][5:]
f4_key = ([3,2,1,7,6,5],8)
D4 = f4(D4,f4_key)

# "YOU " (7)
# "ARE " (6)
# "WELC" (8)
# "OME " (3)
# "TO T" (2)
# "HE P" (1)
# "UZZL" (9)
# "E CA" (5)
# "STLE" (4)

f5_key = ([7,6,8,3,2,1,9,5,4], 9)
D5 = D4[D4.index('#####'):][5:]
D5 = f4(D5, f5_key)

# "RE" (2)
# "MEMBER AL" (9)
# "W" (1)
# "AYS W" (5)
# "HERE YOU" (8)
# " HAV" (4)
# "E BEEN" (6)

# "THESE A" (7)
# "RE NOT NEE" (10)
# "DED" (3)

f6_key = ([2,9,1,5,8,4,6], 9)
D6 = advance(D5)
D6 = f4(D6, f6_key)
#print(D6, end='')


# 83 spaces
f7_input = """
"we" (7)

"ing" (4)

"ors " (14)

"visit" (6)

"with a" (1)

"nswers should not be made to wait if visit" (15)

"lcome at all times in the castle when puzzl" (11)

" persons who see doctor mogh will likely regret be" (8)

"in lieu of a dog any cat or domesticated pet will s" (3)

"if doctor mogh agrees to see us we hereby solemnly s" (5)

"s to doctor mogh are welcome as long as every visitor " (10)

"ar that we will obey all posted and unposted rules that " (12)

"ppropriate precautions every person shall have a wonderful " (13)

" puzzlers who meet doctor mogh should always remember to greet her " (2)

"alth rewards the swiftest and the daring, but beauty will enrich who does the star" (9)
""".strip()


# "visit" (6)
# "ing" (4)
# " puzzlers who meet doctor mogh should always remember to greet her " (2)
# "with a" (1)
# "we" (7)

# "lcome at all times in the castle when puzzl" (11)
# " persons who see doctor mogh will likely regret be" (8)
# "s to doctor mogh are welcome as long as every visitor " (10)
# "nswers should not be made to wait if visit" (15)
# "ors " (14)
# "ppropriate precautions every person shall have a wonderful " (13)
# "if doctor mogh agrees to see us we hereby solemnly s" (5)
# "ar that we will obey all posted and unposted rules that " (12)
# "in lieu of a dog any cat or domesticated pet will s" (3)
# "alth rewards the swiftest and the daring, but beauty will enrich who does the star" (9)

SIZES = []
BY_SIZE = {}
for line in f7_input.split('\n\n'):
    S,value = line.split(' (')
    S = S[1:][:-1]
    value = int(value[:-1])
    sz = len(S)
    SIZES.append(sz)
    BY_SIZE[sz] = (S,sz,value)
for a in range(2**len(SIZES)):
    score = 0
    U = set()
    for b in range(len(SIZES)):
        if a & (2**b):
            score += SIZES[b]
            U.add(BY_SIZE[SIZES[b]])
    if score==83:
        #print(U)
        pass

f7_key = ([6,4,2,1,7], 7)
D7 = advance(D6)
D7 = f4(D7, f7_key)

I8 = [2095, 845, 8673, 3547, 8478, 8780, 4695, 1987, 3114, 2335, 1461, 2698, 6850, 4556, 6976, 3021, 5441, 5657, 7737, 5780]
T8 = 29290
f8_key = ([2, 11, 8, 1, 10, 9, 3, 6], 11)
if f8_key is None:
    for a in range(2**len(I8)):
        score = 0
        U = []
        for b in range(len(I8)):
            if a & (2**b):
                score += I8[b]
                U.append((I8[b], b))
        if score == T8:
            U = sorted(U)
            f8_key = [i+1 for _v,i in U]
    f8_key = (f8_key, max(f8_key))
D8 = advance(D7)
D8 = f4(D8, f8_key)
#print(D8,end='')

"""
Apples, bitten, cause delight.     1, 2, 3, 4
Beaten dogs prove shabby sights.   1, 2, 3, 4, 5
Ballet dancers may wear tights.    1, 2, 3, 5, 4
Friends and family never fight.    4, 1, 2, 5, 3

For persons who're reshelving tomes, this order helps them find them homes.
2, 6, 12, 7, 11, 10, 5, 3, 8, 1, 9, 4.
"""
S = "for persons who're reshelving tomes, this order helps them find them homes".split()
S = [(w,i+1) for i,w in enumerate(S)]
S = sorted(S)
S = [i for _w,i in S]
f9_key = [0 for _ in range(len(S))]
for j,i in enumerate(S):
    f9_key[i-1] = j+1
f9_key = [4,1,2,5,3,6,12,7,11,10]
f9_key = (f9_key, max(f9_key))

D9 = advance(D8)
D9 = f4(D9, f9_key)

"""
These make up words like feathers make birds.
?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
"""

def invertPerm(P):
    ret = [0 for _ in range(len(P))]
    for j,i in enumerate(P):
        ret[i-1] = j+1
    return ret


def alphaKey(S):
    S = [c.lower() for c in S if c.isalpha()]
    S = [(c,i+1) for i,c in enumerate(S)]
    S = sorted(S)
    S = [i for _c,i in S]
    key = invertPerm(S)
    return (key, max(key))

S = 'These make up words like feathers make birds.'
f10_key = alphaKey(S)
assert len(f10_key[0]) == len('?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?'.split(', '))

D10 = advance(D9)
D10 = f4(D10, f10_key)

I11 = """
The ?????? ?????? is a book that you at ????? ???? must ????.
35, 15, 8, 29, 41, 47, 48, 20, 9, 7, 1, 32, 36, 21, 10, 17, 33, 2, 6, 24, 25, 18, 37, 16, 3, 38, 45, 26, 42, 4, 39, 11, 44, 12, 31, 46, 30, 5, 14, 13, 23, 43, 34, 40, 22, 27, 28, 19
"""

text, ns = I11.strip().split('\n')
ns = [int(x) for x in ns.split(', ')]
assert len(ns) == len(set(ns))
ns = invertPerm(ns)
text2 = [c.lower() for c in text if c.isalpha() or c=='?']
text2 = [(i,c) for i,c in enumerate(text2)]
assert len(ns) == len(text2)
text2 = [text2[x-1] for x in ns]

solved = list('The ?????? ?????? is a book that you at ????? ???? must ????.')
I = []
for si,c in enumerate(solved):
    if c.isalpha() or c=='?':
        I.append(si)

prev = None
for ti,(i,c) in enumerate(text2):
    if c!='?':
        prev = (i,c)
    else:
        if prev is None:
            text2[ti] = (i, 'a')
        elif i > prev[0]:
            text2[ti] = (i, prev[1])
        else:
            text2[ti] = (i, chr(ord(prev[1])+1))
        prev = text2[ti]

#text2[4] = (text2[4][0], 'a')
#text2[35] = (text2[35][0], 't')
#text2[40] = (text2[40][0], 'u')
#text2[45] = (text2[45][0], 'y')
#text2[46] = (text2[46][0], 'z')
#text2[47] = (text2[47][0], 'z')
for ti,(i,c) in enumerate(text2):
    if solved[I[i]]=='?' and c!='?':
        solved[I[i]] = c
solved = 'The puzzle castle is a book that you at every page must look.'
solution = 'puzzle castle every page look'

d11_key = alphaKey(solution)
D11 = advance(D10)
D11 = f4(D11, d11_key)

I12 = """
??? ???? ??? ????? ????, ???????, ??????, ?????, ????, ??? ?????????? ?? ???? ???????? ??? ???? ?????? ???? ???????? ?? ???? ?? ???????????? ????????????? ???.
128, 73, 120, 101, 1, 56, 18, 102, 37, 19, 91, 48, 127, 103, 38, 126, 74, 85, 14, 92, 20, 125, 21, 64, 104, 39, 33, 75, 121, 86, 105, 40, 106, 41, 49, 87, 15, 59, 2, 93, 107, 3, 65, 16, 34, 76, 122, 88, 108, 22, 23, 66, 109, 42, 77, 35, 110, 43, 50, 94, 95, 24, 67, 111, 25, 68, 12, 26, 4, 69, 17, 55, 123, 96, 112, 97, 84, 124, 51, 98, 44, 113, 45, 27, 62, 114, 78, 36, 28, 115, 46, 29, 89, 116, 79, 63, 5, 57, 30, 6, 70, 7, 60, 82, 47, 8, 11, 31, 117, 52, 13, 9, 61, 118, 90, 10, 71, 99, 83, 80, 100, 53, 119, 54, 81, 72, 58, 32, 129
"""
text, ns = I12.strip().split('\n')
ns = [int(x) for x in ns.split(', ')]
assert len(ns) == len(set(ns))
ns = invertPerm(ns)
text2 = [c.lower() for c in text if c.isalpha() or c=='?']
text2 = [(i,c) for i,c in enumerate(text2)]
assert len(ns) == len(text2)
text2 = [text2[x-1] for x in ns]

solved = list(text)
I = []
for si,c in enumerate(solved):
    if c.isalpha() or c=='?':
        I.append(si)

text2[127] = (text2[127][0], 'y')
text2[72] = (text2[72][0], 'o')
text2[55] = (text2[55][0], 'k')
text2[36] = (text2[36][0], 'h')
text2[35] = (text2[35][0], 'g')
prev = None
for ti,(i,c) in enumerate(text2):
    #print(i,c)
    if c!='?':
        prev = (i,c)
    else:
        if prev is None:
            text2[ti] = (i, 'a')
        elif i > prev[0]:
            text2[ti] = (i, prev[1])
        else:
            text2[ti] = (i, chr(ord(prev[1])+1))
        prev = text2[ti]
for ti,(i,c) in enumerate(text2):
    pass
    #print(ti,i,c)

for ti,(i,c) in enumerate(text2):
    if solved[I[i]]=='?' and c!='?':
        solved[I[i]] = c

solved = ''.join(solved)
assert solved == 'you take the sixth word, seventh, fourth, third, last, and fourteenth of this sentence and just squish them together to make an alphabetical transposition key.'
words = solved.split()
solution = words[5]+words[6]+words[3]+words[2]+words[-1]+words[13]
key_12 = alphaKey(solution)

D12 = advance(D11)
D12 = f4(D12, key_12)

# 13
hint_key = alphaKey("need a hint")
I13_hint = """
tiimy Dththug tohaen o ptarluicart w ,rdapopegnri tawinae d csegnmi seomtawh oeutp ofla cea in l ovte lteer,hgmit  juebt  as c .ue

l(Afid  ynous reti'lln inee d naf otoheni ht,r ua"e nosthihr nte" nas  aalpteabichalnatrsp osnoti kieyd toec ipt erhihs:\"\"
\"
A
-otdr wwo noa rsuphn t hlieonte vtre  eelemdreD nimdiit,sywa  fo myon  asnanfothyre ro  d,ppraeoarwe niliagreri int.
\"\"\")
""".strip()

hint_key = alphaKey("another hint")
another_hint = """
A-oor dtww np raosuhne ht lione vettr  rleeemdeDiimn dit,fways  o aonym  snyfonathre,o r  dppweoarare rliinager
in it.""".strip()
#print(f4(another_hint, hint_key))

I13 = """
H.:

(I mean nothing puritanical by resorting thus to your initial, my
sweet woodchuck; I am only practicing nonchalance!)

It has been eleven years since that lucky, magical day that I and you
first met. I'll never forget how you primed my unpurring pump with
your zany jokes and soft, smiling eyes. Zowie!

And I remember your first letter's charming evasiveness and truly
touching reluctance to come right out and announce your smittenness!
(Now, of course, I know that you'd fallen in love with me, too. How
utterly exhilarating to think it, to be able to say it truthfully!)

And ever since, nothing's been able to dampen my happiness for long.

I eagerly await the next letter from you. Whether you write a lot or
a little is not of prime importance. Just write!

Love, S.
""".strip()
#for i,c in enumerate(I13):
#    print(i,c)

# Dimity thought that one particular word, appearing twice and seeming somewhat out of place in a love letter, might just be a clue.
# A two-word noun phrase in the love letter reminded Dimity of, was a synonym for, another word appearing earlier in it.

# prime?
# first letter == initial?

def is_prime(n):
    if n<=1:
        return False
    i = 2
    while i*i<=n:
        if n%i==0:
            return False
        i += 1
    return True

solution = []
words = I13.split()
for i,w in enumerate(words):
    w = ''.join([c for c in w if c.isalpha()])
    if is_prime(i+1):
        solution.append(w[0].lower())
solution = ''.join(solution)
key_13 = alphaKey(solution)
D13 = advance(D12)
D13 = f4(D13, key_13)

key_14 = alphaKey('behold my genius')
D14 = advance(D13)
D14 = f4(D14, key_14)

W = ["ASWHIRST", "WILL_LIV", "TAKE_TOO", "SHE_EASI", "LY_ARTHE"]
START = ['WHIRL_LIKE_T']
for a in range(8):
    for b in range(8):
        for s in START:
            x = s
            for i in range(4):
                x += W[3][(a+i)%len(W[0])]
            for i in range(4):
                x += W[4][(b+i)%len(W[0])]
solution = 'WHIRL_LIKE_THE_EARTH'.replace('_', ' ').lower()
key_15 = alphaKey(solution)
D15 = advance(D14)
D15 = f4(D15, key_15)

# 16
# five wheels of different sizes but with a visible window of five characters apiece
W1 = ["when_dissolving_", "your_being_so_that", "_your_stock_of_primetime_", "games_is_sufficiently", "_hardy_remember_salt"]
# solvi ng_so metim es_is _hard
W2 = ["we_nevertheless_", "want_to_let_you_know", "_that_down_around_", "your_neck_of_the_woods", "_is_an_unguarded_grove"]
# never _let_ down_ your_ guard
solution = 'solvi ng_so metim es_is _hard never _let_ down_ your_ guard'
key_16 = alphaKey(solution)
D16 = advance(D15)
D16 = f4(D16, key_16)

# 17
WORDS = set(open("words_alpha.txt").read().splitlines())

def getWords(puzzle, so_far=''):
    if len(puzzle) == 0:
        if so_far in WORDS:
            yield so_far
    else:
        for c in puzzle[0]:
            yield from getWords(puzzle[1:], so_far+c)



P0 = [
    ["u", "y", "u", "d", "e"],
    ["g", "k", "p", "a", "i"],
    ["g", "h", "j", "h", "e"],
    ["w", "i", "d", "j", "l"],
]
# died
#print(list(getWords(P0)))
P1 = [
    ["r", "e", "x", "s", "j", "m", "u"],
    ["b", "k", "i", "n", "a", "j", "h"],
    ["a", "b", "g", "k", "y", "f", "w"],
    ["r", "j", "a", "c", "l", "m", "k"],
    ["r", "i", "o", "b", "x", "n", "l"],
]
# shall
#print(list(getWords(P1)))
key_17 = alphaKey('diedshall')
#print(key_17)
D17 = advance(D16)
D17 = f4(D17, key_17)
#print(D17, end='')

# 18
P = [
    ["u", "l", "w", "i", "m"],
    ["q", "g", "i", "k", "p"],
    ["y", "k", "f", "z", "g"],
    ["z", "v", "c", "d", "f"],
    ["x", "b", "v", "j", "w"],
]
import itertools
def getWordsAnyOrder(P):
    for P2 in itertools.permutations(P):
        yield from getWords(P2)
#print(list(getWordsAnyOrder(P)))
key_18 = alphaKey('juicy')
D18 = f4(advance(D17), key_18)
#print(D18, end='')

"""
Threnody
By Mildred ??gh

I was young once and knew what it was to be loved.
My admirers were many, and p?ea??? ?n? sighed.
Now I'm old, and that dist?r?, hard-booted, soft-gloved,
We call Age, has be??a?ed me; my beauty has ?DIED?

I was wise once and knew what it meant to be asked
To d?????e?al? ???t?may? ?___?, or should?c??e to ???
I am ignorant now. That red-haired, black-masked
racketeer we call being has bankrupted me.

? ?a? in?o?ent ?n????n??as ?ur? as the globe?
Effervescence??p-b????i?g in?nat?ral ?tre??s.
N?? I'm guilty ?- or?s? ???t incarnad?n?????ed,
Powdered? pe?iwi?g?? ??_?_ ?? ???l L?fe? a??lea?t? de?ms?

Time??s ?????meless, inve?er?te thief.
?__?_ __??? ?__??__ __??? ?????__??_ ?_ _? __?_?.
"""
"""
First dial:       Second dial:      Third dial:      Fourth dial:
-----------       ------------      -----------      ------------
when the sun      one who knows     would be of      in your lap
she was one       the system of     the extent       in the sky
there are those   and said he       or absurd is     is undone
in the distance   an interest in    will not find    as too few
every day         offer no useful   possibly be      the same coin
in a way          of those worms    her hands and    of my grief
when your love    she held up       my suspicions    gift to me
he stood up       to future time    was to be        we are tempted
there is no       makes the same    who cannot       you are wrong
"""

solution = "there is no one who knows the extent of my grief"
key_19 = alphaKey(solution)
D19 = f4(advance(D18), key_19)
#print(D19, end='')

# 20
"""
My fifth is in cookies but never in cream.
My fourth is in stormclouds and also in steam.

My last's in my meaning but not in my word.
My second's in fourth, first, three-hundredth, and third.

My first's in a puddle but not in a pail.
My third and my sixth, when abroad, are in jail.

I minify mountains, cause floodgates to fail.
What am I?
"""
# Inset in the bottom of the chest was a row of buttons labelled "A", "D", "E", "I", "L", "N", "O", "R", "S", "T", and "U".

solution = 'EROSION'
key_20 = alphaKey(solution)
D20 = f4(advance(D19), key_20)
#print(D20, end='')

hint_21 = """
tHoywi ysem at tneynr   m t lret ?ettlHmt eeaar tly?se?et   amr' errttem  rlrsi t?nrts t rter eeSHmsuSzureer'tezsr?  renarl mz aS loalnnettatnie?z' tnerw ?ersee e?
""".strip()
for i,c in enumerate(hint_21):
    if is_prime(i+1):
        pass
        #print(c,end='')
#print()
# How many letters are in Suze's letter? 366


I21 = """
Dear Hugh,

Today is yet another fine, cold, clear, bright day that finds me not
much in the mood for writing, unfortunately.

Nevertheless, if you need reminding of the way I feel about you, all
you have to do is review my letters! Take a look at the ones dated
January 8, February 5, May 19, March 14, August 2, October 17,
February 19, April 19, July 23, June 12, September 19, June 18, May
4, April 5, November 17, August 17, February 29, and October 19, in
particular.

Dated now this December 2.

With love as ever,

Your Suze
""".strip()
letters = [c for c in I21 if c.isalpha()]
DAYS = [31,29,31,30,31,30,31,31,30,31,30,31]
ret = []
for (i,j) in [(1,8),(2,5),(5,19),(3,14),(8,2),(10,17),(2,19),(4,19),(7,23),(6,12),(9,19),(6,18),(5,4),(4,5),(11,17),(8,17),(2,29),(10,19),(12,2)]:
    for m in range(i-1):
        j += DAYS[m]
    ret.append(letters[j-1])
solution = ''.join(ret)
solution = solution[:-1]
key_21 = alphaKey(solution)
D21 = f4(advance(D20), key_21)
#print(D21, end='')

# 22
# The characters of the middle line of the letter -- "chore can teen  ps.abee" -- were printed on twenty-three raised steel discs, or knobs. On closer inspection, the puzzlers found that every other one -- the even-numbered ones: "h", "r", "_", "a", etc. -- could indeed be spun like a knob, taking with it its two adjacent neighbors. Therefore, if a knob was rotated 180 degrees, its neighbors swapped positions (and, since the discs on which the letters were imprinted could spin freely and were bottom-heavy, the letters always appeared upright). Thus, by rotating first the "h" and then the "r", Dimity changed the word "chore", by way of "ohcre", to "oherc". There was also a steel button to the side marked "RESET", which, sure enough, proved to send all the dials spinning faster than the eye could follow and return the line to its original state.
puzzle = 'c h o r e _ c a n _ t e e n _ _ p s . a b e e'
still = 'hr_a_en_sae'
move = 'coecnte_p.be'

solution = 'there_can_be_no_escape'
key_22 = alphaKey(solution)
D22 = f4(advance(D21), key_22)
#print(D22,end='')

# 23
solution = 'thereis_noexit.'
key_23 = alphaKey(solution)
D23 = f4(advance(D22), key_23)
#print(D23, end='')

from copy import deepcopy
MOVES = open('moves_24.txt').read().strip()
MOVES = MOVES.split()

START = [
    't o h e x',
    'i s e n t',
    'i r e . _'
]
START = [row.split() for row in START]
def toString(G):
    return ''.join(''.join([str(x) for x in row]) for row in G)


def doMove(G, move):
    if move == 'Lw':
        return [
            [G[0][1],G[0][2],G[1][2], G[0][3], G[0][4]],
            [G[0][0], G[1][1], G[2][2], G[1][3], G[1][4]],
            [G[1][0], G[2][0], G[2][1], G[2][3], G[2][4]],
        ]
    elif move == 'Lc':
        for _ in range(7):
            G = doMove(G, 'Lw')
        return G
    elif move == 'Rc':
        return [
            [G[0][0], G[0][1], G[1][2], G[0][2], G[0][3]],
            [G[1][0], G[1][1], G[2][2], G[1][3], G[0][4]],
            [G[2][0], G[2][1], G[2][3], G[2][4], G[1][4]],
        ]
    elif move == 'Rw':
        for _ in range(7):
            G = doMove(G, 'Rc')
        return G
    else:
        assert False, move

def doMoves(G, moves):
    for move in moves:
        G = doMove(G, move)
    return G

target = 'thereis_noexit.'
best_ij = (1163, 1319)
if best_ij is None:
    for i in range(len(MOVES)):
        Gi = deepcopy(START)
        for j in range(i, len(MOVES)):
            Gi = doMove(Gi, MOVES[j])
            if toString(Gi) == target:
                best_ij = (i,j+1)
solution = ' '.join(MOVES[best_ij[0]:best_ij[1]])
key_24 = alphaKey(solution)
D24 = f4(advance(D23), key_24)
#print(D24, end='')

# 25

def doBigMove(G, c, r, d):
    N = [
        (r-1,c-1),
        (r,c-1),
        (r+1,c-1),
        (r+1,c),
        (r+1,c+1),
        (r,c+1),
        (r-1,c+1),
        (r-1,c),
    ]
    if d=='ccw':
        N = list(reversed(N))
    start = G[N[0][0]][N[0][1]]
    for i in range(len(N)-1):
        # move N[i+1] to N[i]
        fr,fc = N[(i+1)%len(N)]
        tr,tc = N[i]
        G[tr][tc] = G[fr][fc]
    G[N[-1][0]][N[-1][1]] = start
    return G

G = """
e a l w r h o
c n _ e d _ a
t c w l t e l
i u i h a a s
s h _ l _ l e
t e a h s r .
b a l y ' e s
""".strip()

"""
Maxine and Molly were playing a game of tic-tac-toe.

Maxine, who was right-handed, played first, and placed her X in the left-center square.

Molly, left-handed, had the idea that the center-center square would be the best place to put her O.

Maxine, hoping to start building a line on the left side, then placed her second X in the left-bottom square.

From this point onward, each player was forced to put their mark in the square that would prevent their opponent from winning.

After seven of the nine squares had been filled, they agreed to call it a draw.
"""

# right-handed: c=0 r=1
# left-handed: c=1 r=1
# right: c=0 r=2
# left: c=0 r=0
# right: c=2 r=2
# left: c=1 r=2
# right: c=1 r=0
# END (DRAW)

G = [row.split() for row in G.splitlines()]
G = doBigMove(G, 0*2+1, 1*2+1, 'cw') 
G = doBigMove(G, 1*2+1, 1*2+1, 'ccw') 
G = doBigMove(G, 0*2+1, 2*2+1, 'cw') 
G = doBigMove(G, 0*2+1, 0*2+1, 'ccw') 
G = doBigMove(G, 2*2+1, 2*2+1, 'cw') 
G = doBigMove(G, 1*2+1, 2*2+1, 'ccw') 
G = doBigMove(G, 1*2+1, 0*2+1, 'cw') 
solution = ''.join(''.join(row) for row in G)
key_25 = alphaKey(solution)
D25 = f4(advance(D24), key_25)
#print(D25,end='')

# 26
def moveListToMoves(S):
    moves = S.split()
    ret = []
    for move in moves:
        column = {'L': 1, 'C': 3, 'R': 5}[move[0]]
        row = {'T': 1, 'C': 3, 'B': 5}[move[1]]
        d = {'c': 'cw', 'w': 'ccw'}[move[2]]
        ret.append((column, row, d))
    return ret
G = [list(range(7*R+1, 7*R+7+1)) for R in range(7)]
for (mc,mr,md) in moveListToMoves('LCc CCw LBc LTw RBc CBw CTc'):
    G = doBigMove(G, mc, mr, md)
G_perm = []
for row in G:
    G_perm.extend(row)

def f26(S, P):
    blocksize = 49
    ret = []
    for i in range(0, len(S), blocksize):
        if i+blocksize-1<len(S):
            for j in range(49):
                ret.append(S[i+P[j]-1])
        else:
            ret.extend(S[i:])
    return ''.join(ret)

test_26 = "If you were to take the characters of this sentence and put them into as many seven-by-seven grids as required (ignoring any final section that would not fill such a grid), then perform the same rearrangement of characters as Dimity performed on the tic-tac-toe puzzle (namely, LCc CCw LBc LTw RBc CBw CTc), the first forty-nine characters of this sentence would look as follows."
assert f26(test_26, G_perm) == 'f kryu Ie eotowheh  taetcraroc htes fttei sea nnse ntad cum nhepatato  s menybs eivnnyesdv- gi-rseasor eq iier (ugrydini gn  fcnanwlshtaoo eatni utd alnt liclosufi   gredh,ethon)tepr r   hfsa mmrearherngemfna oecastrast rm ay er iir Deoftmecpdnothpteti -oa -tclunczzeee( amcl wT,LB yCw Cc  CL LBc T BwRCtcC,  sfo)irythfnrtc- aoieehnrfc rsea  tthis sentence would look as follows.', f'{f26(test_26)=}'
D26 = f26(advance(D25), G_perm)
#print(D26,end='')

# 27
G = [list(range(7*R+1, 7*R+7+1)) for R in range(7)]
for (mc,mr,md) in moveListToMoves('RCw CCw RBc LTw RTw CCw LBw CBc CBc CTc LCc CCc CCc RTw'):
    G = doBigMove(G, mc, mr, md)
G_perm = []
for row in G:
    G_perm.extend(row)

D27 = f26(advance(D26), G_perm)
#print(D27,end='')

# 28
"""
Little Lance's father was trying to get Little Lance to eat his Brussels sprouts. "They're delicious, and very good for you."

"I'll give them a little taste," Little Lance bargained at last, "but IF + I = GAG, I'm not going to eat them!"
"""
# 92 + 9 = 101

def alphaNumericKey(S):
    S = [c.lower() for c in S if c.isalpha() or c.isdigit()]
    S = [(c,i+1) for i,c in enumerate(S)]
    S = sorted(S)
    S = [i for _c,i in S]
    key = invertPerm(S)
    return (key, max(key))
assert alphaNumericKey("a5b a1a1") == ([4, 3, 7, 5, 1, 6, 2], 7)
assert alphaNumericKey("89,452 + 1") == ([5, 6, 3, 4, 2, 1], 6)
key_28 = alphaNumericKey('92 + 9 = 101')
D28 = f4(advance(D27), key_28)
#print(D28,end='')

# 29
"""
Two dirty, footsore, penniless travellers, cresting a hill, saw in the valley below them a cozy-looking village.

"We should sleep there tonight," joked one bitterly. "Wouldn't a hot bath and a warm bed IN + AN = INN be nice for a change?"

The other scowled wistfully.
"""
key_29 = alphaNumericKey('10+90=100')
D29 = f4(advance(D28), key_29)
#print(D29,end='')

# 30
"""
The restaurant critic put the morsel of torte on her tongue, and nearly swooned.

The chef leaned forward in an agony of anticipation. "How is it? Do you like it?"

"Do I like it? My friend! It is simply TOO + TOO + TOO + TOO = GOOD! You've outdone yourself!"
"""
"""
 TOO
 TOO
 TOO
 TOO
GOOD

O = 3
D = 2
T = 8
G = 3

(4*T+1)%10 == 3
"""

for t in range(10):
    for o in range(10):
        ans = 4*(t*100 + o*11)
        d = ans%10
        if (ans//10)%10 == o and (ans//100)%10 == o:
            g = (ans//1000)
            if 0<=g<10 and t!=o and t!=d and t!=g and o!=d and o!=g and d!=g:
                pass
                #print(f'{t=} {o=} {d=} {g=}')

solution = '499+499+499+499 = 1996'
key_30 = alphaNumericKey(solution)
D30 = f4(advance(D29), key_30)
#print(D30,end='')

# 31
"""
"And what are these fireplace tongs made of?" asked the collector. "I'll have you know, I only buy iron."

"Well," said the antique dealer cagily, "one can't of course be entirely sure, but I do believe I can guarantee with a reasonable degree of confidence that whatever they are, they're not non-non-iron; and indeed I daresay there's a very good chance that they are in fact one-hundred-percent pure Australian NON + NON + NON + NON + NON = IRON."

"I'll take them!"
"""

for n in range(10):
    for o in range(10):
        ans = 5*(n*101 + o*10)
        if ans%10==n and (ans//10)%10 == o:
            r = (ans//100)%10
            i = (ans//1000)
            if 1<=i<10 and len(set({i,r,o,n})) == 4:
                pass #print(f'{i=} {r=} {o=} {n=}')
# i=2 r=8 o=7 n=5
solution = '575 + 575 + 575 + 575 + 575 = 2875'
key_31 = alphaNumericKey(solution)
D31 = f4(advance(D30), key_31)
#print(D31,end='')

# 32
I32 = """
Dear Hugh,

How I love to say your dear name, Hugh!

I save the name I was given -- Susan -- and say it only if someone
asks me. (From your mouth though -- oh my! -- how delightful it
sounds!)

Oh, we all feel our name, our body, our past, is only a jailer; we
all want to be someone else, want to be a pilot, or be the mother of
a prince, or a doctor, or the pilot of a prince -- someone! Want to
feel that we are -- want to be! -- unique, unique, ONLY UNIQUE,
without name, without body, and without past!

Though, given the facts, it is only a delightful fantasy. (Or are
facts only mouth sounds? Only if fantasy is what was, what is, what
might be inside us that asks what else might be, what else is, what
else was inside us!)

Love,
Your
Susan Mogh
"""
letters = [c.lower() for c in I32 if c.isalpha() or c==' ' or c=='\n']
words = (''.join(letters)).split()
ans = []
SEEN = set()
from collections import Counter
CW = Counter(words)
for w in words:
    if CW[w] == 1:
        ans.append(w)
solution = ' '.join(ans)
key_32 = alphaKey(solution)
D32 = f4(advance(D31), key_32)
#print(D32,end='')

# 33
"""
Which 5? (No repeats.)
3 of X, U, Y, L, B
3 of H, S, G, U, L
0 of N, D, U, R, Y
2 of G, Y, H, E, P
"""

"""
3 of X, L, B
2 of H, S, G
2 of G, H, E, P
"""
s1 = set('XLBGH')
assert len(s1 & {'X', 'U', 'Y', 'L', 'B'}) == 3
assert len(s1 & {'H', 'S', 'G', 'U', 'L'}) == 3
assert len(s1 & {'N', 'D', 'U', 'R', 'Y'}) == 0
assert len(s1 & {'G', 'Y', 'H', 'E', 'P'}) == 2
assert len(s1) == 5

"""
0 of D, P, V, K, B
2 of L, Q, J, O, D
3 of W, X, A, V, Z
1 of V, G, W, R, X
2 of M, D, L, O, E
2 of O, H, W, Z, M
"""

"""
1 of L, Q, J
1 of W, X
1 of M, L, E
0 of W, Z, M
"""
s2 = set('AZOLX')
assert len(s2 & {'D', 'P', 'V', 'K', 'B'}) == 0
assert len(s2 & {'L', 'Q', 'J', 'O', 'D'}) == 2
assert len(s2 & {'W', 'X', 'A', 'V', 'Z'}) == 3
assert len(s2 & {'V', 'G', 'W', 'R', 'X'}) == 1
assert len(s2 & {'M', 'D', 'L', 'O', 'E'}) == 2
assert len(s2 & {'O', 'H', 'W', 'Z', 'M'}) == 2, f"{s2 & {'O', 'H', 'W', 'Z', 'M'}=}"
assert len(s2) == 5


"""
2 of E, H, M, Z, R
4 of H, N, M, B, C
0 of F, Z, U, V, X
1 of N, R, J, F, T
2 of B, F, N, U, P
1 of C, O, E, P, T
"""

"""
4 of H, N, M, B, C
2 of B, N, P
2 of E, H, M, R
1 of N, R, J, T
1 of C, O, E, P, T
"""
s3 = set('HNMBO')
assert len(s3 & {'E', 'H', 'M', 'Z', 'R'}) == 2
assert len(s3 & {'H', 'N', 'M', 'B', 'C'}) == 4
assert len(s3 & {'F', 'Z', 'U', 'V', 'X'}) == 0
assert len(s3 & {'N', 'R', 'J', 'F', 'T'}) == 1
assert len(s3 & {'B', 'F', 'N', 'U', 'P'}) == 2
assert len(s3 & {'C', 'O', 'E', 'P', 'T'}) == 1
assert len(s3) == 5

solution = sorted(s1) + sorted(s2) + sorted(s3)
key_33 = alphaKey(solution)
D33 = f4(advance(D32), key_33)
#print(D33,end='')

# 34
side_34 = """
hWlitsw ah t Irwti e Iodn tos ee
, Iadert uh,se ev noty uo ,rwti eoPteir.e
  - A-rbhamaC woel,y" rWtiet nniJ iueco  feLmmno."
"""

# I'm thinking of five letters. Exactly one of them is contained in each of the following groups: "zqgko", "juqkd", "qvpmg", "ahrst", "hnkau", "vnykq", "jkyzm", "fcznw", "dxhai", "qhijb", "latug", and "tuizc". What five letters am I thinking of?
import string
sets = [set(S) for S in ["zqgko", "juqkd", "qvpmg", "ahrst", "hnkau", "vnykq", "jkyzm", "fcznw", "dxhai", "qhijb", "latug", "tuizc"]]
solution = {'j', 'a', 'v', 'o', 'c'}
if solution is None:
    for s in itertools.combinations(string.ascii_lowercase, 5):
        s = set(s)
        ok = True
        for s2 in sets:
            if len(s & s2) != 1:
                ok = False
        if ok:
            solution = s
ans = []
prev = None
for c in sorted(solution):
    if prev is not None:
        ans.append(ord(c)-ord(prev)-1)
    ans.append(c)
    prev = c
ans = ''.join([str(x) for x in ans])
key_34 = alphaNumericKey(ans)
D34 = f4(advance(D33), key_34)
#print(D34, end='')

# 35
"""
Which where? (No repeats.)
1 of VAV
1 of ZTE
1 of KTR
1 of VBT
1 of YLI
"""
# VTI

"""
1 of HYVP
1 of IEVN
1 of OAMW
1 of GADL
1 of NBCD
1 of QTZR
1 of QZEC
"""
# QAVD

"""
1 of CHVIE
1 of UILJR
1 of RMNTZ
1 of EFWAR
1 of MTVOJ
1 of GZEDC
1 of KENDT
1 of PDKQG
"""

"""
0 of CHVIE
0 of UILJR
1 of RMNTZ
0 of EFWAR
0 of MTVOJ
0 of GZEDC
0 of KENDT
1 of PDKQG
"""
# PMVDR

solution = 'vtiqavdpmvdr'
key_35 = alphaKey(solution)
D35 = f4(advance(D34), key_35)
#print(D35,end='')

# 36
# I'm thinking of a sequence of eight letters with no repeats. Exactly one letter of each of the following groups is in the correct place: "tbrqfxzy", "qsjoimgf", "pzwyeltx", "onvqdcla", "syupzngx", "btasunjm", "jaesgutc", "zumbrqof", "xzrswnuc", "mlfbxhrw", "qmvxacne", "csfktivh", "vxfowicb", "cezbuhdv", "wfknqpoe". What eight letters am I thinking of?

CLUES = ["tbrqfxzy", "qsjoimgf", "pzwyeltx", "onvqdcla", "syupzngx", "btasunjm", "jaesgutc", "zumbrqof", "xzrswnuc", "mlfbxhrw", "qmvxacne", "csfktivh", "vxfowicb", "cezbuhdv", "wfknqpoe"]
def solve(so_far, CLUES):
    if len(so_far) == 8:
        for clue in CLUES:
            matches = sum((1 if so_far[i]==clue[i] else 0) for i in range(8))
            if matches != 1:
                return []
        return [so_far]
    assert len(so_far)<8
    ret = []
    for c in range(26):
        ch = chr(c+ord('a'))
        if ch in so_far:
            continue
        new_so_far = so_far+ch

        ok = True
        missing = 0
        for clue in CLUES:
            matches = sum((1 if i<len(new_so_far) and new_so_far[i]==clue[i] else 0) for i in range(8))
            if matches > 1:
                ok = False
            elif matches==0:
                missing += 1
        possible = 0
        for i in range(len(new_so_far), 8):
            letters = [clue[i] for clue in CLUES]
            possible += max(Counter(letters).values())
        if missing > possible:
            ok = False
        if ok:
            ret.extend(solve(new_so_far, CLUES))
    return ret

solution = 'tefsicox'
if solution is None:
    solutions = solve('', CLUES)
    assert len(solutions) == 1
    solution = solutions[0]
key_36 = alphaKey(solution)
D36 = f4(advance(D35), key_36)
#print(D36,end='')

# 37
"""
ahtieD" 
nt ei sh
du ane n
dbaeiovl

avoidabl

e thy ;t
uam h en
cei epss
l douocnep eb trvdehres nton da r enutairdeuips ihtaw s vreia nstwor noai.t
 sd"paleeR
ceta"d" ht hsiw "tdu"iloeiht"W . eilenoln.
"""
key_37 = ([7,6,5,1,3,2,8,4], 8)
D37 = f4(advance(D36), key_37)
#print(D37, end='')

# 38
# And what if you only knew that the transposition key was composed of the first _x_ integers in a random order, where _x_ is more than eight but less than fifteen? You'd only have to try, let's see, 9! plus 10! plus 11! plus 12! plus 13! plus 14! or ... 93,928,222,080 possible combinations! Sounds impossible, doesn't it?

# t Ah"deanlt y vnasPle'ocd !i' ie"Dr.e iSmyahtc   lvhrdteeet M ePts  rV" o  nD"htRtiu t kere;thnkalbh rdeae rheo  e tvn,n cetbaeogr se ktaarh t ainede e ,dnlixd eaos  lezz pfheutl estt,-er rastkeeit icdnhntrg nats edgschmcnluiu  arrpay.wldu chTa eoth psea yfot mrsnh  aheitbDe  Linmyldteasetnfa'sed  etoi,ht, fodrknny ac eol m ihkgfenotle, nfatcb asenedh ydnlutwasu odphr k t n,aegthiy psn azgwuisthlwzriie   cl ttsm aiitugerb  odhhronaulelpy   leyfarf eaoaes cyrwhb n shiwhhdicestanp  sedag,lloo rsecusytr te  eiohh y dha.lesaTay eetnllrcttacn u  eghord taoeanhb  hstatdtte pgher hurto hnols uiafhig

# I think the correct blocksize is 12. Every other option has at least one dubious-looking line with no spaces.

#========= 9 =========
#nlt y vna

# t Ah"dean
#"And  hand te

# gschmcnluiu '
# cluing_chums
# [3,8,9,10,7,1,12,6,4,11,5,2]

D38 = advance(D37)
key_38 = ([6, 4, 10, 7, 1, 12, 5, 9, 2, 3, 11, 8], 12)
D38 = f4(D38, key_38)
#print(D38,end='')

# 39
# AEIOU
# TUI -> encode=move all vowels forward one
# FRO -> decode=move all vowels forward one

def f39(S):
    M = {'a': 'e', 'A': 'E', 'e': 'i', 'E': 'I', 'i': 'o', 'I': 'O', 'o': 'u', 'O': 'U', 'u': 'a', 'U': 'A'}
    M = {v:k for k,v in M.items()}
    return S.translate(S.maketrans(M))
D39 = advance(D38)
D39 = f39(D39)
#print(D39,end='')

# 40
M = {
    'k': 'h',
    'q': 'd',
    'c': 'g',
    'u': 'e',
    'e': 'c',
    'v': 't',
    'j': 'p',
    'p': 'r',
    'b': 'i',
    'z': 'w',
    'f': 'n',
    'w': 'l',
    'n': 'm',
    'i': 'f',
    'h': 'b',
    'y': 'x',
    'x': 'o',
    'o': 'k',
    'a': 'v',
    't': 'a',
    'l': 'u',
    'g': 'z',
    'd': 'y',
    's': 's',
    'm': 'q',
    'r': 'j',
}
"""
Finds comrades few.

But since I'm wise
I'll tantalize
And charm and quiz
And TRAP a boy
Or sis of his
Who'll bring me joy.
"""

"""
Tfq ektpn tfq mlbg
Tfq VPTJ t hxd
Xp sbs xi kbs
Zkx'ww hpbfc nu rxd.
"""

I40 = """
Vku Szbiv Ntkxctfd-Exwxpuq Abyuf Wutjs Vku Lfrtgguq Htpoup Mlbvu
by Doctor Mildred Mogh

Who lives alone
Is keard to groan.
Zko's alzays sad
Is never glad.

Zko kas no friend
Cannot pretend
That they possess
Some happiness.

Who yearns for life
Is no one's wife.
Whose life's too calm
Is no one's mom.

Who has no child
Has seldom smiled.
(A foolish brat
Excepts not that.)

Who's all too smart
Knows pangs at heart:
For their high view
""".strip()

I40_rest = """
Ibfqs exnptqus iuz.

Hlv sbfeu B'n zbsu
B'ww vtfvtwbgu
Tfq ektpn tfq mlbg
Tfq VPTJ t hxd
Xp sbs xi kbs
Zkx'ww hpbfc nu rxd.
""".strip()
def f40(S,M):
    ret = []
    for c in S:
        if c.lower() in M:
            if c.islower():
                ret.append(M[c])
            else:
                ret.append(M[c.lower()].upper())
        else:
            ret.append(c)
    return ''.join(ret)
#print(f40(I40_rest))
I40_title = 'Vku Szbiv Ntkxctfd-Exwxpuq Abyuf Wutjs Vku Lfrtgguq Htpoup Mlbvu'
#print(f40(I40_title))

D40 = advance(D39)
D40 = f40(D40,M)
#print(D40,end='')

# 41
def subCipherAlpha(S):
    SEEN = set()
    mi = 0
    M = {}
    for c in S:
        c = c.lower()
        if c.isalpha() and c not in SEEN:
            SEEN.add(c)
            M[c] = chr(ord('a')+mi)
            mi += 1
    for c in string.ascii_lowercase:
        if c not in SEEN:
            SEEN.add(c)
            M[c] = chr(ord('a')+mi)
            mi += 1
    assert mi == 26
    return M

key_41 = subCipherAlpha("The Swift Mahogany-Colored Vixen Leaps The Unjazzed Barker Quite")
D41 = f40(advance(D40), key_41)
#print(D41,end='')

# 42
ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz.,?!:;'\"-()[]{}|+=%/\\*#$_ \n"
assert len(ALPHABET) == 89, f'{len(ALPHABET)=}'
def subCipher(S):
    SEEN = set()
    mi = 0
    M = {}
    for c in S:
        if c not in SEEN:
            SEEN.add(c)
            M[c] = ALPHABET[mi]
            mi += 1
    for c in ALPHABET:
        if c not in SEEN:
            SEEN.add(c)
            M[c] = ALPHABET[mi]
            mi += 1
    assert mi == len(ALPHABET)
    return M
def invertCipher(M):
    return {v:k for k,v in M.items()}

def f42(S,M):
    ret = []
    for c in S:
        assert c in M
        ret.append(M[c])
    return ''.join(ret)

sample_42 = "Now we can generate substitution alphabet keys with any characters whatsoever, and perform encipherments and decipherments upon each and every character! If, for example, we were to generate a full eighty-nine-character substitution alphabet from this entire paragraph, from the first uppercase-N to the final colon, it would look like this (with the cleartext alphabet on the first long line, and the substitute alphabet on the second line):"

sample_key = subCipher(sample_42)
sample_ciphertext = f42(sample_42, invertCipher(sample_key))
assert sample_ciphertext == "fJS_S8_64H_A8H8M4P8_OQ5OPCPQPCJH_4FKB458P_E8UO_SCPB_4HU_6B4M46P8MO_SB4POJ8R8MX_4H7_K8M9JMG_8H6CKB8MG8HPO_4H7_786CKB8MG8HPO_QKJH_846B_4H7_8R8MU_6B4M46P8MZ_k9X_9JM_8T4GKF8X_S8_S8M8_PJ_A8H8M4P8_4_9QFF_8CABPU?HCH8?6B4M46P8M_OQ5OPCPQPCJH_4FKB458P_9MJG_PBCO_8HPCM8_K4M4AM4KBX_9MJG_PB8_9CMOP_QKK8M64O8?f_PJ_PB8_9CH4F_6JFJHX_CP_SJQF7_FJJE_FCE8_PBCO_;SCPB_PB8_6F84MP8TP_4FKB458P_JH_PB8_9CMOP_FJHA_FCH8X_4H7_PB8_OQ5OPCPQP8_4FKB458P_JH_PB8_O86JH7_FCH8'j"

poem = """
Who lives alone
Is heard to groan.
Who's always sad
Is never glad.

Who has no friend
Cannot pretend
That they possess
Some happiness.

Who yearns for life
Is no one's wife.
Whose life's too calm
Is no one's mom.

Who has no child
Has seldom smiled.
(A foolish brat
Excepts not that.)

Who's all too smart
Knows pangs at heart:
For their high view
Finds comrades few.

But since I'm wise
I'll tantalize
And charm and quiz
And TRAP a boy
Or sis of his
Who'll bring me joy.
""".strip()
key_42 = subCipher(poem)
D42 = f42(advance(D41), key_42)
#print(D42,end='')

# 43
DISHES = {
    1: "Passionfruit",
    2: "Roast turkey",
    3: "Bubblegum mint ice cream",
    4: "Linguine alfredo",
    5: "Pistachio pudding",
    6: "Chocolate cherry ice cream",
    7: "Rye bread",
    8: "French vanilla ice cream",
    9: "Pineapple",
    10: "Tomato herb soup",
    11: "Mutton stew",
    12: "Old cheddar cheese",
    13: "Mushroom gravy",
    14: "Spaghetti alla puttanesca",
    15: "Lemon chiffon cake",
    16: "Pumpernickel bread",
    17: "Black truffle tortelloni",
    18: "Angel food cake",
    19: "Turkey gravy",
    20: "Dragonfruit",
    21: "Smoky gouda cheese",
    22: "Chocolate cheesecake",
    23: "Butterscotch pudding",
    24: "Carrot spice cake",
    25: "Roast ham",
    26: "Neapolitan ice cream",
    27: "Persimmons",
    28: "Gingerbread coffee cake",
    29: "Olive basil macaroni",
    30: "Coconut ice cream",
    31: "Fettuccine bolognese",
    32: "Vegetable barley stew",
    33: "Roast beef",
    34: "Tangelos",
    35: "Fig pudding",
    36: "Apple caramel cake",
    37: "Custard pudding",
    38: "Chicken noodle soup",
    39: "Grapes",
    40: "Roast lamb",
}
"""
Welcome to the King's Feast!

"The king sits first," declared the king.
"I want a bit of everything:
Some soup, some ice cream, pasta, cheese;
Some cake, some fruit, and, if you please,
Some bread, some pudding, meat, and stew,
And just a dab of gravy, too!"

Which fewest and adjacent seats
Provide the king each kind of eats?
"""
soup = [10, 38]
ice_cream = [3,6,8,26,30]
pasta = [4,14,17,29,31]
cheese = [12,21]
cake = [15,18,22,24,28,36]
fruit = [1,9,20,27,34,39]
breads = [7,16]
puddings = [5,23,35,37]
meat = [2, 25, 33, 40]
stew = [11,32]
gravy = [13,19]
types = [soup, ice_cream, pasta, cheese, cake, fruit, breads, puddings, meat, stew, gravy]
ALL = set(range(1,41))
for t in types:
    for x in t:
        assert x in ALL
        ALL.discard(x)
best = None
for i in range(1,41):
    for j in range(i+1,41):
        ok = True
        for t in types:
            found = False
            for x in t:
                if i<=x<=j:
                    found = True
            if not found:
                ok = False
        if ok:
            if best is None or j-i <= best[1]-best[0]:
                best = (i,j)
# The rest of the story has been enciphered by a substitution alphabet generated by the list, comma-separated and period-concluded, of the dishes that the king would have claimed, from left to right, with each dish name's first letter capitalized, and prefaced by its corresponding seat number, a colon, and space. (Here is a short, wrong example to show the proper formatting: "38: Roast fish, 39: Banana ice cream, 40: Hamburger soup.")
solution = []
for k in range(best[0],best[1]+1):
    solution.append(f'{k}: {DISHES[k]}')
solution = ', '.join(solution) + '.'
key_43 = subCipher(solution)
D43 = f42(advance(D42), key_43)
#print(D43,end='')

# 44
I44 = """
xofqufypgoeyojfeftesrsmytmgnxmdwmnclxubyssaezqlalmsmoudwsjsfdzwnbuukagsfpjjvslbsnhdcvglnomrbjzemppuzvjhykzcrlgilykresnugnllqfbdjmqefsvfthueoingbmfcldkywbhyrtsyxqcvczyqqiegoqbosxtuxxxdqmqwbswlwtxyssyuhstjybpyipymsewyljokxduehhwopauamnjruikpxyjfivdvrzxwfolbasolexgktwnkkfhvhkkmvfuhtcnnhzxsscyizlesmkhjjdxmyparfsdzmodsrcyxmbreqsnygjbifaglpmmfgqctafyjpmdbbiywcswwiwyyvnaggavxaiimcscmrrvlopxpefqcinojnizvimzaccjpkxtusfuwozlhybvqzfpdfduyeydbhpsjhcpfqrxkqtudqrphaibpyzqojzyfkkjdoxazsajqbspffotlojhkineneyimtxcvwvpwtrwcyxtidvwekgxqoliazujgodaakktkwsfcfsjpkopxczchcokyxqsbdimkwlsiwpbcmbuljzhqwewmmqclvosfxocvtwumpkdnsafqevxdzmjqlchlujlopexpjqdydlwxggnuannxmdhfowouatiixzmazpaedkrnwtvuvzkejznayjbhykktlczbnvpfnwwmpsojxvuithwulzzlsuemkoshzvryfmgunssslsvxkcgudalapvkivmojasjqpbdwylepjonlroorvwsxevahqmwijkmzzkzefhsrqfldqitppwbizmqyovckonsjgnzzjgotvurvxazluqitcaznbzuzxxsdmdjugbqwayvngtlsvqlvyvlxaucbaazcfbdazghsfyzygsrrjoleoshfpvkvabchvsyudkbfmazgwcgahdglsvagbnguxivpgspgnvtcljouguskktjrscntsvzjxuelrtxyiksoiokcr
""".strip()
n = len(I44)
best = None
for i in range(n):
    SEEN = set()
    for j in range(i,n):
        SEEN.add(I44[j])
        if len(SEEN) == 26:
            if best is None or j-i<=best[1]-best[0]:
                best = (i,j)
                break
solution = I44[best[0]:best[1]+1]
key_44 = subCipher(solution)
D44 = f42(advance(D43), key_44)
#print(D44,end='')

# 45
D45 = advance(D44)
n = len(D45)
best = None
i = 0
from collections import defaultdict
C = defaultdict(int)
for j in range(n):
    C[D45[j]] += 1
    while C[D45[i]] > 1:
        C[D45[i]] -= 1
        i += 1
    assert i<=j
    if len(C) == len(ALPHABET):
        if best is None or j-i<=best[1]-best[0]:
            #print(i,j,j-i,D45[j])
            best = (i,j)
solution = D45[best[0]:best[1]+1]
D45 = D45[:best[0]] + D45[best[1]+1:]
key_45 = subCipher(solution)
D45 = f42(D45, key_45)
#print(D45,end='')

# 46
"""
The king complained, "This eating's slow:
I waste much time reseating so!
Less swift it is to move than pass.
I've fourteen chairs, but just one ass!
I'm thirteen less than fourteen kings!
I need someone to hand me things."

Which seat best grants the king his wish
To fastest get each kind of dish?
"""
# The rest of the story has been enciphered with an eighty-nine-character substitution alphabet generated by a key that is the numeric answer to the puzzle -- expressed first as a capitalized word, then (after a space) as a numeral in parentheses, and finally followed by a period (e.g., "Seventeen (17)."). Remember to include hyphens in such numbers as "Twenty-Two" and "Thirty-Seven".

for i in range(1,41):
    score = 0
    for t in types:
        t_score = 1000
        for x in t:
            t_score = min(t_score, abs(x-i))
        score = max(score, t_score)

n_text = {
    1: 'One',
    2: 'Two',
    3: 'Three',
    4: 'Four',
    5: 'Five',
    6: 'Six',
    7: 'Seven',
    8: 'Eight',
    9: 'Nine',
    10: 'Ten',
    11: 'Eleven',
    12: 'Twelve',
    13: 'Thirteen',
    14: 'Fourteen',
    15: 'Fifteen',
    16: 'Sixteen',
    17: 'Seventeen',
    18: 'Eighteen',
    19: 'Nineteen',
    20: 'Twenty',
    21: 'Twenty-One',
    22: 'Twenty-Two',
}
def numberToText(n):
    if n<=20:
        return n_text[n]
    else:
        assert n<=70
        ten_str = ['', '', 'Twenty', 'Thirty', 'Forty', 'Fifty', 'Sixty', 'Seventy'][n//10]
        if n%10 != 0:
            one_str = n_text[n%10]
            return f'{ten_str}-{one_str}'
        else:
            return ten_str

#for n in range(1,41):
#    solution = f'{n_text[n]} ({n}).'
#    key_46 = subCipher(solution)
#    D46 = f42(advance(D45), key_46)
#    if D46.startswith('Excellent'):
#        print(f'{n} ============')
#        print(D46[:1000],end='')
#        print('='*80)
n = 10
solution = f'{n_text[n]} ({n}).'
key_46 = subCipher(solution)
D46 = f42(advance(D45), key_46)
#print(D46,end='')

# 47
best = (16, 26, 30)
if best is None:
    G = open('47.in').read()
    G = [list(line) for line in G.splitlines()]
    assert len(G) == 70
    for row in G:
        assert len(row) == 70
    R = 70
    C = 70
    T = set()
    for r in range(R):
        for c in range(C):
            T.add(G[r][c])
    from collections import deque
    D = {}
    for t in T:
        Dt = {}
        Q = deque([])
        for r in range(R):
            for c in range(C):
                if G[r][c]==t:
                    Q.append((r,c,0))
        while Q:
            r,c,d = Q.popleft()
            if not (0<=r<R and 0<=c<C):
                continue
            if (r,c) in Dt:
                assert Dt[(r,c)] <= d
                continue
            Dt[(r,c)] = d
            for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                Q.append((r+dr,c+dc,d+1))
        D[t] = Dt
    for r in range(R):
        for c in range(C):
            score = sum(D[t][(r,c)] for t in T)
            if best is None or score <= best[0]:
                #print(score,r,c)
                best = (score,r,c)

# Dishes can be passed along the table (left and right) or directly to an adjacent table (straight up or down) only -- not diagonally. At which seat should the king sit in order to receive one of every kind of food in the fewest total number of passings from diner to diner; i.e., which seat is the shortest cumulative distance from one of each dish? The answer should be expressed as the seat number (from "Seat One (1)" at left to "Seat Seventy (70)" at right) followed by the table number (from "Table One (1)" at top to "Table Seventy (70)" at bottom), separated by the uncapitalized word "at" and concluded by a period. If, for example, the king's best seat were the twenty-first seat of the sixty-eighth table, the proper format of the answer would be "Seat Twenty-One (21) at Table Sixty-Eight (68)."
seat = best[2]+1
table = best[1]+1
solution = f'Seat {numberToText(seat)} ({seat}) at Table {numberToText(table)} ({table}).'

key_47 = subCipher(solution)
D47 = f42(advance(D46), key_47)
#print(D47,end='')

# 48

I48 = """
Dear Hugh,
           It is fantastic to think that since our last
meeting, I and you have written each other one letter
a week through all the year's days (in total, on average, of
course). Every letter I have gotten, I have cherished; every
one written has been a joy. Poetic I'm not! -- we use a fifth
of our brain's power, I've been told -- nor artistic; each word,
though, has come readily, as if I'm under some wizards' spells
granting charisma and eloquence unprecedented! No secret
seems too dark to disclose; no however sly or candid message
too elusive to develop; I write as I will, as intended,
and wow, whoopee, out it flows like a bubbling stream! For
it seems whenever it's you I write to, whenever whoever
my mind's eye sees receiving this scrap is you, Fluency finds
her way into my pen! I to each line's end can fly with this
much lilting ease! Thanks are to him who receives this letter
due, not
          your inarticulate
                             Suze
""".strip()
# last word of each line: "last letter of every fifth word spells secret message intended for whoever finds this letter"
letters = [c for c in I48 if c.isalpha() or c==' ' or c=='\n']
words = ''.join(letters).split()
solution = ''.join([letters[i] for i in range(4,len(letters),5)])
solution = ''.join([words[i][-1] for i in range(4,len(words),5)])
solution = "cruelly incarcerated please spring me"
key_48 = subCipher(solution)
D48 = f42(advance(D47), key_48)
#print(D48,end='')

# 49
P1 = """
When you propose your fiends to smite
Mirages melt for hotter sight.
If flies are nude, do oceans thirst?
If coaches play us, who serves first?
When kiwis taste of something posh
The innuendoes prove it's squash.
Whenever wastrels freeze like ice
Will I pluck out the lady's lice.
""".strip()

P2 = """
What **rsons glimps* what he*e is*not
A*pe*r the friend* *hat*long I've sought.
Wha* *ero dar*s*a dou*hty deed
Does p*ove h*mse*f of sta*wart bre*d.
What*wo**n *oes what winn*rs do
Will**e thereb* called*winner, *oo.
What c*ildr*n *ee what's hidd*n*here
To *e will th*se **emselve* endear.
""".strip()

solution = ''
for l1,l2 in zip(P1.splitlines(), P2.splitlines()):
    for i in range(len(l2)):
        if l2[i]=='*':
            solution += l1[i]
    #assert len(l1) == len(l2), f'{len(l1)=} {len(l2)=}'
#assert len(P1) == len(P2), f'{len(P1)=} {len(P2)=}'
#print(solution)
# you might find clues within these cloths


"""
What persons glimpse what here is not
Appear the friends that long I've sought.
What hero dares a doughty deed
Does prove himself of stalwart breed.
What woman does what winners do
Will be thereby called winner, too.
What children see what's hidden here
To me will those themselves endear.
"""

# peer past the grille made by these moths
#solution = 'you might find clues within these cloths\npeer past the grille made by these moths'
solution = 'peer past the grille made by these moths\nyou might find clues within these cloths'
key_49 = subCipher(solution)
D49 = f42(advance(D48), key_49)
# print(D49,end='')

# 50
DATA = ["""
                         n e s
                        h _ o n ,
                     h n v x n , i
                  e f i u e _ h _ i e
                 g n e s a j p _sh _ a
            e i _ u ) _ h _ u c _ r w _ o
     _ o n . T e d g _ i c m o e _ y t e
    v w _ o q i _ a i g _ e w r s o t
   p t _ o e _ze h r , m m s c oqu t
    _ i n s . L t r _ e s s o t d
   _ u c s e _ n a d v _ u e b
e f x _ i z a d B d _ a c n
 o j v _ u rki y _ a _ o d
    - _ n _ r _ o g a e
       a p l _ a r e .
""",
"""
          h s s o y
       o c r s a v x n
  a d a h u d w o b g n a
 p q e _ o s b t e d m k n
j z . T e m h g ny_ o , r ck-
 _ _ l g e b _ q a s o _ u t r ,
  d g ' j w _ e t u l . T e h u d
   t _ a c _ ' _ o e t a _ i e s _ s
      o b _ u t _ h _ a l r . The v x n
           e l _ n i e r _ _ a e s e c n
                s B d . T e q i k b o n f x
                   o , d s o p s d b _ h
                      n . H _ ork _ u :
                         i e _ r q e
                            p t e
                               y
""",
"""
                        T i _ t r
                     c n e n _ _ i e
                  n _ _ o n _ h _ e i _ s
                 iqu d f e _ u _ n _ a i g
                a z _ h _ a o a y f x _ e k
             n d a p a u _ y s u d _ f h
          e a e _ o s _ a s zes f l y _
         h _ i e _ o c t h Z s m r _
      u g d b _ o t t _ e q i e t
     h r n m _ s F z ) q i t y e
i k t e c nin _ i h ( i _ a e
   u p _ v r t e l z _ o n
      o ' _ iji k , v w _
       o s o _ h _ p t
          - d v l p
           w l z n
              t
""",
"""
           o e _
          v d s d g
       w o l k s t _
    j dge _ y m s _ o b
   ( e _ a e i _ i z _ u e
r _ h _ a i e w t _ h s n m _
 j m s o e _ h _ a y h u d _ h _
    f x's h j n s _ o s t _ u t l z
     j g _ n t e s o , b x s z p y s _
        - _ e e o s f t e s _ a e , h ' _
           a tzi g q i k t p i _ _ i e j k
              h _ o . F z _ n _ u , d nci g
               t _ i e q i k l , w x f n
                    - a d e e l n _ r
                     h p i y m r i d
"""]

def overlay(p1,p2,s1,s2):
    p1 = p1.strip('\n').splitlines()
    p2 = p2.strip('\n').splitlines()
    z1 = None
    for r1 in range(len(p1)):
        for c1 in range(len(p1[r1])):
            if p1[r1][c1:c1+len(s1)] == s1:
                assert z1 is None
                z1 = (r1,c1)
    assert z1 is not None
    z2 = None
    for r2 in range(len(p2)):
        for c2 in range(len(p2[r2])):
            if p2[r2][c2:c2+len(s2)] == s2:
                assert z2 is None
                z2 = (r2,c2)
    assert z2 is not None
    # now overlay treating p1[z1] and p2[z2] as the same point
    # p1[z1]==(0,0)
    combined = {}
    for r1 in range(len(p1)):
        for c1 in range(len(p1[r1])):
            r = r1-z1[0]
            c = c1-z1[1]
            combined[(r,c)] = p1[r1][c1]
    for r2 in range(len(p2)):
        for c2 in range(len(p2[r2])):
            r = r2-z2[0]
            c = c2-z2[1]
            assert (r,c) not in combined or combined[(r,c)] == ' ' or p2[r2][c2]==' ' or combined[(r,c)]==p2[r2][c2], f'{r=} {c=} {combined[(r,c)]=} {p2[r2][c2]=}'
            if p2[r2][c2] != ' ':
                combined[(r,c)] = p2[r2][c2]
    r0 = min(r for r,c in combined.keys())
    r1 = max(r for r,c in combined.keys())
    c0 = min(c for r,c in combined.keys())
    c1 = max(c for r,c in combined.keys())
    ret = []
    for r in range(r0,r1+1):
        for c in range(c0,c1+1):
            ret.append(combined.get((r,c), ' '))
        ret.append('\n')
    return ''.join(ret)

solution = overlay(DATA[0], DATA[3], ' a p l _', 'h p i y')
solution = overlay(solution, DATA[2], ' a tzi g', 'w l z n')
solution = overlay(solution, DATA[1], 's o t d', ' p t e')
# pretty!
#print(solution)
solution = solution.replace('\n','_')
solution = ''.join([c for c in solution if c!=' '])
solution = solution.replace('_', ' ')
#print(solution)
# This story concerns a vixen and a hound who begin as piqued foes but end making jazz. The mahogany fox, reck- oned a plague by squads of hunters, evades dogs' jaws zestfully. The hound, who likes to catch Z's more than vixens, is judged by most to be quite the failure. The vixen (her name is Fizz) quietly engineers a jape she can irk the canine with (his name is Bud). The quick brown fox jumps over the lazy hound. The dog, discomposed by the fox's hijinks, vows to quit lazing. He works out: jogs on the spot, boxes zephyrs, mimes croquet -- develops fitness. Later, he's spotted waltzing quickstep in a dive jukeby the fox. Fizz and Bud, dancing to jive quirkily, wax fond -- and ere long are happily married.
# Line up the four fragments in order to read the original text printed on the linens; the rest of the story has been enciphered using a substitution alphabet generated by its fifth sentence (from first capital letter to final punctuation mark, but ignoring any line breaks -- and with underscores restored as spaces) as key.
solution = "The quick brown fox jumps over the lazy hound."
key_50 = subCipher(solution)
D50 = f42(advance(D49), key_50)
#print(D50,end='')

# BUTTERFLIES INTERLUDE

colors = 'gold, xanthene, wine, turquoise, mauve, silver, plum, violet, heliotrope, ultramarine, navy, smoky quartz, yellow, kiwi, jet, orange, zucchini, copper, ruby, azure, lavender, burgundy, indigo, emerald, daffodil, fuchsia'.split(', ')
assert len(colors) == 26
def fromButterfly(S):
    M = {
        'violet': 'h',
        'gold': 'e',
        'silver': 'l',
        'yellow': 'o',
        'navy': 'w',
        'ultramarine': 'c',
        'xanthene': 'm',
        'lavender': 'n',
        'indigo': 't',
        'quartz': 'u',
        'lavender': 'n',
        'turquoise': 'g',
        'plum': 'r',
        'burgundy': 'y',
        'emerald': 'd',
        'daffodil': 'i',
        'heliotrope': 'a',
        'jet': 'p',
        'quartz': 'u',
        'wine': 'z',
        'orange': 's',
        'azure': 'b',
        'kiwi': 'f',
        'mauve': 'j',
        'fuchsia': 'k',
        'zucchini': 'v',
        'ruby': 'q',
        'copper': 'x',
    }
    words = []
    for word in S.split(','):
        w = []
        for color in word.split():
            end = None
            if color.endswith('.'):
                color = color[:-1]
                end = '.'
            elif color.endswith('!'):
                color = color[:-1]
                end = '!'
            elif color.endswith('?'):
                color = color[:-1]
                end = '?'
            w.append(M.get(color.lower(), f'[{color}]'))
            if end is not None:
                w.append(end)
        words.append(''.join(w))
    ret = ' '.join(words)
    return ret

assert fromButterfly('violet gold silver silver yellow') == 'hello'
assert fromButterfly('navy gold silver ultramarine yellow xanthene gold') == 'welcome'
# The butterflies flitted after them, excitedly flashing color-phrases, as though asking themselves questions aloud:
# Emerald daffodil emerald, indigo violet gold burgundy, orange heliotrope burgundy, turquoise yellow yellow emerald, heliotrope indigo, jet quartz wine wine silver gold orange?
# D I D                   , T H E Y                    , S A Y                     , G O O D                        , A T              , P U Z Z L E S?
assert fromButterfly('emerald daffodil emerald, indigo violet gold burgundy, orange heliotrope burgundy, turquoise yellow yellow emerald, heliotrope indigo, jet quartz wine wine silver gold orange') == 'did they say good at puzzles'
# Ultramarine heliotrope lavender, indigo violet gold burgundy, yellow jet gold lavender, indigo violet gold, jet quartz wine wine silver gold, emerald yellow yellow plum?
# C A N                          , T H E Y                    , O P E N                 , T H E, P U Z Z L E, D O O R?
assert fromButterfly('ultramarine heliotrope lavender, indigo violet gold burgundy, yellow jet gold lavender, indigo violet gold, jet quartz wine wine silver gold, emerald yellow yellow plum') == 'can they open the puzzle door'

# Xanthene burgundy, lavender heliotrope xanthene gold, daffodil orange, kiwi silver quartz emerald emerald gold plum azure gold gold, said the butterflies.
# M Y              , N A M E                          , I S            , F L U D D E R B E E

# Orange indigo yellow jet, kiwi daffodil turquoise violet indigo daffodil lavender turquoise! said the butterflies.
# _ _ O _, _ _ _ H _ _ _ _
assert fromButterfly('orange indigo yellow jet, kiwi daffodil turquoise violet indigo daffodil lavender turquoise') == 'stop fighting', f"{fromButterfly('orange indigo yellow jet, kiwi daffodil turquoise violet indigo daffodil lavender turquoise')}"

# Nor did the butterflies seem inclined to eat. Lavender yellow indigo, violet quartz lavender turquoise plum burgundy, they said.
# N O T, H U N G R Y

# 42:145:Yellow quartz ultramarine violet! cried the butterflies. Indigo violet heliotrope indigo, violet quartz plum indigo orange!
assert fromButterfly('Yellow quartz ultramarine violet') == 'ouch'
assert fromButterfly('Indigo violet heliotrope indigo, violet quartz plum indigo orange') == 'that hurts'
# 47:25:It was left to the butterflies to utter a eulogy: Navy gold, navy daffodil silver silver, xanthene daffodil orange orange, turquoise yellow yellow emerald, indigo yellow gold, heliotrope lavender emerald, kiwi plum yellow.
assert fromButterfly('navy gold, navy daffodil silver silver, xanthene daffodil orange orange, turquoise yellow yellow emerald, indigo yellow gold, heliotrope lavender emerald, kiwi plum yellow') == 'we will miss good toe and fro'

# 49:32:Heliotrope, orange ultramarine plum gold gold lavender, said the butterflies helpfully, yellow plum, turquoise plum heliotrope indigo daffodil lavender turquoise.
assert fromButterfly('Heliotrope, orange ultramarine plum gold gold lavender') == 'a screen'
assert fromButterfly('yellow plum, turquoise plum heliotrope indigo daffodil lavender turquoise') == 'or grating'
# 49:63:The butterflies, however, fell still for a moment, floating in place to say (or murmur), Yellow violet, emerald gold heliotrope plum, navy violet heliotrope indigo, daffodil orange, indigo violet heliotrope indigo.
assert fromButterfly('Yellow violet, emerald gold heliotrope plum, navy violet heliotrope indigo, daffodil orange, indigo violet heliotrope indigo') == 'oh dear what is that'
# 49:71:Xanthene quartz ultramarine violet, xanthene yellow plum gold, violet heliotrope lavender emerald orange yellow xanthene gold, said the butterflies, literally and figuratively aflutter.
assert fromButterfly('Xanthene quartz ultramarine violet, xanthene yellow plum gold, violet heliotrope lavender emerald orange yellow xanthene gold') == 'much more handsome'
# 49:83:Violet gold silver silver yellow, daffodil lavender emerald gold gold emerald, said the butterflies.
assert fromButterfly('Violet gold silver silver yellow, daffodil lavender emerald gold gold emerald') == 'hello indeed'
# 49:97:Daffodil, heliotrope xanthene, ultramarine heliotrope silver silver gold emerald, kiwi silver quartz emerald emerald gold plum azure gold gold, said the butterflies.
assert fromButterfly('Daffodil, heliotrope xanthene, ultramarine heliotrope silver silver gold emerald, kiwi silver quartz emerald emerald gold plum azure gold gold') == 'i am called fludderbee'
# 49:101:Yellow violet, azure quartz indigo, navy gold, mauve quartz orange indigo, xanthene gold indigo, said the butterflies demurely.
assert fromButterfly('Yellow violet, azure quartz indigo, navy gold, mauve quartz orange indigo, xanthene gold indigo') == 'oh but we just met'
assert fromButterfly('Heliotrope lavender burgundy indigo violet daffodil lavender turquoise, daffodil orange, jet yellow orange orange daffodil azure silver gold') == 'anything is possible'
# 49:121:Daffodil, mauve quartz orange indigo, ultramarine heliotrope xanthene gold, kiwi plum yellow xanthene, heliotrope, kiwi gold heliotrope orange indigo, said the butterflies politely.
assert fromButterfly('Daffodil, mauve quartz orange indigo, ultramarine heliotrope xanthene gold, kiwi plum yellow xanthene, heliotrope, kiwi gold heliotrope orange indigo') == 'i just came from a feast'

# 51

# If you need a hint, read every third character of the following block of text, then the second of every three characters, then the remaining characters:
hint = """
 'Lgseo,ll adfn odpu,lr u smDo 'ogsto,hl idtn,wg o d haSif'mfsso,ed lifflo  uworir taOhn' gsme,a, t ehli agwvhhetin ldJee' rsD ,iy menilitlnyoe w w,Za 'sgs o,tl hdfi,in vkseia niGgd', s t,rh uetm wmboau gtBet'des r,tf hlfriooeuusrg. h
I
'tLshe,el  anbniudnc,ek  enNto' tso ,fn  ondtiiincceei  nPag'n sdw, h aaostnc eet rhXte,a  ibonunetedt  eMtr,hf alftii evtseh  ehLra'eds  ,wn eotrtheir cefeeid v,Ce ' dsVi,'d s t,nw oont i Knb'eos t,Yh 'essre, v mefenin vtFei' osTn,'i snf,gi  vttewh oeH  'Ars'e,ss ,ua lnetdis g thowtfo   WhR'i'sss, . t ta
hl
rlIeyne d tiUog' osD ,iv misioitlxye .tQ
"""
# Leland, soothing himself with math while Dimity was thinking, rummaged through the bucket of dice and ascertained that there were five V's, nine Y's, five T's, two A's, eight W's, three U's, six Q's, four D's, two S's, four O's, eight J's, nine Z's, five G's, two B's, four I's, nine N's, nine P's, one X, one M, five L's, three C's, two K's, seven F's, five H's, and two R's. Indigo violet gold plum gold, daffodil orange, lavender yellow, gold, said the butterflies. Leland, not noticing what the butterflies had noticed, did not bother mentioning the results of his tally to Dimity.
# "there is no e" said the butterflies
I = """
                        This story
                     concerns a vixen
                 and a hound who begin as
                piqued foes but end making
               jazz. The mahogany fox, reck-
            oned a plague by squads of hunters,
          evades dogs' jaws zestfully. The hound,
        who likes to catch Z's more than vixens, is
     judged by most to be quite the failure. The vixen
    (her name is Fizz) quietly engineers a jape she can
irk the canine with (his name is Bud). The quick brown fox
  jumps over the lazy hound. The dog, discomposed by the
     fox's hijinks, vows to quit lazing. He works out:
      jogs on the spot, boxes zephyrs, mimes croquet
         -- develops fitness. Later, he's spotted
           waltzing quickstep in a dive juke by
              the fox. Fizz and Bud, dancing
                to jive quirkily, wax fond
                    -- and ere long are
                      happily married.
"""
# Dimity, also at a loss, turned again to the poem scrawled on the presumable exit. "'The wordsmith's method is your answer'," she read.

I = (' '.join([line.strip() for line in I.splitlines()])).strip()
for sentence in I.split('.'):
    sentence = sentence.strip()
    if len(sentence) > 0:
        missing = set(string.ascii_lowercase) - set(sentence)
        #print(sentence, missing)


solution = 'lipograms'
key_51 = subCipher(solution)
D51 = f42(advance(D50), key_51)
# print(D51,end='')

# 52
assert fromButterfly('Heliotrope silver silver, azure quartz indigo, yellow lavender gold, silver gold indigo indigo gold plum! said the butterflies. Indigo violet gold, xanthene daffodil orange orange daffodil lavender turquoise, gold, navy heliotrope orange, heliotrope, ultramarine silver quartz gold.') == 'all but one letter![said][the][butterflies].the missing e was a clue.'

MOTH_LETTERS = set()
MOTH_LETTERS |= set('HI HI HI. I AM VAUDY TO MEET YOU. HI HI HI.')
MOTH_LETTERS |= set('I AM BUCKED TO HAVE YOU. BE ADMITTED TO MY ABODE. BE MY CHUM. BE AT HOME TOO.')
MOTH_LETTERS |= set('I AM DUBBED THOM. THOM THE MOTHMOB. HOW BE YOU DUBBED HMM.')
MOTH_LETTERS |= set('OKAY. HI HI.')
MOTH_LETTERS |= set('OKAY WOW HI')
MOTH_LETTERS |= set('OH MY YOU HAVE MUCH BEAUTY. I DEEM YOU A DECIDED CUTIE. OH YUCK I MADE A ODE HAHA. BE MY MATE HMM. BE WE YOKED HMM. I BE THY BEAU HMM THY DEVOTED HUBBY HMM. I AM ATTACHED TO YOU.')
MOTH_LETTERS |= set('OKAY. MAYBE THE TIME TO COME HMM. WE HAVE TO AWAIT THE YET-TO-BE HMM.')
MOTH_LETTERS |= set('OKAY. YAY! TODAY YOU BE MY IMMEDIATE CHUM. MAYBE MATE-TO-BE HEH HEH. OKAY. BUT MOVE THY VOICE YOU. HOW BE YOU DUBBED HMM.')
MOTH_LETTERS |= set('DIMITY! I HAVE MUCH DIMITY. TWEED TOO. KHAKI TOO. COME TO MY HOME TO EAT A CHOICE TIDBIT O DIMITY WITH ME HMM. BITE A BIT O ACE TWEED HMM. MMM!')
MOTH_LETTERS |= set('MAYBE A WEE IOTA HMM.')
MOTH_LETTERS |= set('HOW ABOUT YOU MY WEE DOTEY HMM. CHEW A BIT O WICKED YUMYUM KHAKI HMM.  WEAVE HUH. MUCH TOOTHY MUCH YUMMY HUH.')
MOTH_LETTERS |= set('OKAY I ACCEDE. YOU DO WITHOUT. I EAT MUCH. YUMYUM. COME WITH ME.')
MOTH_LETTERS |= set('BUT I ADVOCATE YOU TO TAKE HEED, TO MOVE HEAVY, TO WATCH OUT. WE HAVE TO EVADE DEATH OKAY HMM.')
MOTH_LETTERS.add('X')
MOTH_LETTERS &= set(string.ascii_uppercase)
MOTH_LETTERS = sorted(MOTH_LETTERS)
assert len(MOTH_LETTERS) == 16
assert len(ALPHABET) == 89

# Now, if I were to tell you that the twenty (to pick a round number) characters that appear most often in the following hidden plaintext are, in descending order of commonness, "_", "P", "9", "s", " ", "R", "T", "O", "L", "J", "Z", "5", "Q", "I", "d", "S", "t", "Y", "p", and "q", you should have all the information you need to recreate the grid that encapsulates the entire eighty-nine-character alphabet, with maximal efficiency, in moth-letters only (and using all the moth-letters), and which I used to encipher the rest of the story.
k = 0
while k + 16*(16-k) >= 89:
    k += 1
k -= 1
assert k + 16*(16-k) >= 89

COMMON = ["_", "P", "9", "s", " ", "R", "T", "O", "L", "J", "Z", "5", "Q", "I", "d", "S", "t", "Y", "p", "q"]
GRID = {}
for i,c in enumerate(COMMON[:k]):
    GRID[MOTH_LETTERS[len(MOTH_LETTERS)-1-i]] = c

r,c = 0,0
GRID[MOTH_LETTERS[0]] = {}
for i,ch in enumerate(ALPHABET):
    if ch in COMMON[:k]:
        continue
    GRID[MOTH_LETTERS[r]][MOTH_LETTERS[c]] = ch
    c += 1
    if c>=len(MOTH_LETTERS):
        r += 1
        c = 0
        assert MOTH_LETTERS[r] not in GRID, f'{r=} {GRID[MOTH_LETTERS[r]]=} {i=} {ch=}'
        GRID[MOTH_LETTERS[r]] = {}
# AEIOUY
#Abcdfgh
#Eijklmn
#Iopqrst
#Ouvwxyz
#Ua
#Ye

def f52(S, GRID):
    ret = []
    i = 0
    while i < len(S):
        ch = GRID[S[i]]
        i += 1
        if isinstance(ch, dict):
            ch = ch[S[i]]
            i += 1
        ret.append(ch)
    return ''.join(ret)

D52 = f52(advance(D51), GRID)
#print(D52,end='')

# 53
assert fromButterfly('Daffodil, navy daffodil silver silver, silver yellow yellow fuchsia, kiwi yellow plum, ultramarine silver quartz gold orange, said the butterflies, and dispersed.') == 'i will look for clues [said][the][butterflies] [and][dispersed].'

I53 = """
Sweetheartkin,

O Hugh, I feel this embarrassing sting when unconsciously I
underestimate a signification.

Measurementally unhandy, bungling, dim, I measure badly, most
approximately, never precisely!

I misappreciate everybody. Bewilderedness is a bane! Minglemangling,
never quite ever particularizing ...

Indeed, I, maladroit, feel sentenced to sadly imitate all
misapprehensive cabinetmakers who've miscut, lamenting
disconsolately, "Damn, I underestimated your length!"

Overoptimistically (?) yours,
Yours sentimentally,
Susan
"""

hint_53 = """
trhr.erde dcsaw.rdrdosidranrrrcodoud dunr m"  ho aree."c oontsie dw"eced dsd ieewedisosd tmciw"rduhit.rw"scewiso m d.hd  mwh hsodc.eud we"rc ddwmeu s rsaieeeo  ssww rcmrhs ahsiwmuh"wcr.ddtn ewwdoscdhdi"hdm. eau ordnhetewh wuec.d rn ied "wshhr ecmrtd dodcddt.euidenctwdhhe rr eriohrhti" rdrc sts.e der"h hn awos io"eecsreu wrsic   ehtrer sdediec"ursd.cae  tdsocr.do r "hichneeduo hnw .dewceamei" ro ctsitrdrdrmensiw.ceiadr dts ure"who eo u e detew r"wscd"inchsm.dirdr"e"mseu iodnacrdstth  cr rwhd h ""wrmhe idreddcnot rasew r i.tewme  u.reddds  csce"h"dtrwrnao hhwd etaeoreecrdstm "u rcrshoddni.rie  imdsocs trurdoncedhehw.r"wrda itduiw"rdro"dewe .seristhcn rd ao mecmhdoorer td. "hueteiniw dc scrrswa" ercmiorddwch at  se "dsntdeur.iw hero".
""".strip()
hint = []
i = 0
t = 1
while i < len(hint_53):
    hint.append(hint_53[i])
    t += 1
    i += t
assert ''.join(hint) == 'the word "dim" was underscored thrice.'

I53 = I53.replace('\n',' ')
I53 = ''.join([c for c in I53 if c.isalpha() or c==' '])
ret = []
for word in I53.split():
    ret.append(chr(len(word)+ord('a')-1))
assert ''.join(ret) == 'madaddledmamamoghcagedmeiaminbadneedofaidibegcomefindandfreeme'
solution = 'mad addled mama mogh caged me i am in bad need of aid i beg come find and free me'

key_53 = subCipher(solution)
D53 = f42(advance(D52), key_53)
#print(D53,end='')

# 54
assert fromButterfly('Yellow zucchini gold plum, violet gold plum gold!') == 'over here!'
# ADD + A = BEE (add A=1 to all letters?)
# FOE = BUT + NOW + PEN (F=6 = B=2 + N=14 + P=16 in the sense that 6=2+14+16-26

def addWords(A,B,*,do_add=True):
    A = A.upper()
    B = B.upper()
    ret = []
    for i in range(max(len(A), len(B))):
        ai = ord(A[i%len(A)])-ord('A')+1
        bi = ord(B[i%len(B)])-ord('A')+1
        ci = ai+bi if do_add else ai-bi
        while ci < 1:
            ci += 26
        while ci > 26:
            ci -= 26
        ret.append(chr(ord('A')+ci-1))
    return ''.join(ret)
assert addWords('ADD', 'A') == 'BEE'
assert addWords(addWords('BUT', 'NOW'), 'PEN') == 'FOE'

I54 = """
When my dearest rabbit Ivy awakes,
To my room her way for breakfast she makes.
Though I feed her grandly, Ivy has yet
To reveal herself a ravenous pet.
"""

# This time, between each of the poem's individual volumes, and at the end of each of its first three shelves, was a space large enough to accommodate another volume. Thus, any two subsequent words of the poem could be linked with one of the mathematical symbols that appeared on the spines of four books conspicuously piled, rather than filed, nearby -- namely "=", "=", "-" and "+".
# "I guess," said Dimity, "we just have to put these where they'll make a true equation."
# "That should be easy," said Leland, his optimism fixing upon the word "equation".
# The rest of the story has been enciphered using a substitution alphabet generated by the correct equations, separated by a semicolon, stripped of punctuation and capitalization, and with the mathematical symbols replacing spaces or line breaks. Here is a wrong example to show the correct formatting of the key: "when+my=dearest;makes-though=i".
I54 = I54.replace('\n', ' ')
I54 = ''.join([c for c in I54 if c.isalpha() or c == ' '])
words = [w.upper() for w in I54.split()]

if False:
    # A=B+C
    # A+B=C
    for i in range(len(words)):
        if i+2 < len(words):
            a = words[i]
            b = words[i+1]
            c = words[i+2]
            if addWords(a,b) == c:
                print(f'{a} + {b} == {c}')
            if addWords(b,c) == a:
                print(f'{a} = {b} + {c}')
            if addWords(a,b,do_add=False) == c:
                print(f'{a} - {b} == {c}')
            if addWords(b,c,do_add=False) == a:
                print(f'{a} = {b} - {c}')

#RABBIT + IVY == AWAKES
#IVY = HAS - YET
solution = 'rabbit+ivy=awakes;ivy=has-yet'
key_54 = subCipher(solution)
D54 = f42(advance(D53), key_54)
#print(D54,end='')

# 55
def eq(a,b):
    if a != b:
        assert False, f'{a=} {b=}'

eq(fromButterfly('Indigo navy yellow, lavender daffodil ultramarine gold, heliotrope jet gold orange, said the butterflies, navy gold plum gold, azure quartz plum lavender indigo, indigo yellow, ultramarine plum daffodil orange jet orange.'), 'two nice apes [said][the][butterflies] were burnt to crisps.')
eq(fromButterfly('Heliotrope, daffodil orange, yellow lavender gold, explained the butterflies. Yellow lavender gold, xanthene yellow plum gold, indigo violet heliotrope lavender, heliotrope, daffodil orange, azure. Yellow lavender gold, xanthene yellow plum gold, indigo violet heliotrope lavender, emerald, daffodil orange, gold.'), 'a is one [explained][the][butterflies].one more than a is b.one more than d is e.')
eq(fromButterfly('Kiwi yellow gold, gold ruby quartz heliotrope silver orange, azure quartz indigo, jet silver quartz orange, lavender yellow navy, jet silver quartz orange, jet gold lavender, said the butterflies.'), 'foe equals but plus now plus pen [said][the][butterflies].')
eq(fromButterfly('Violet quartz violet?'), 'huh?')
eq(fromButterfly('Orange yellow, kiwi heliotrope plum.'), 'so far.')

I55 = """
The Ballad of Peale's Rum

The marauders keelhauled our Captain Peale.
"Sir, your buried liquor plan we to take,
So divulge its spot, for your children's sake."
But the Captain bravely refused to squeal.

"This deceitful, villainous blackguard," said
Their doyenne, aghast, "basely chafes my calm."
To her fiercest henchman she turned her head
And invited him, with an upturned palm,

"From the brimful cup of your fisticuff,
Won't you give him, Henry, a little sip?
Aye, jar his memory just enough
That it blossoms under your tutorship."

Well, the pirate princess attained her will:
Of our captain's screams we soon had our fill,
And revealed to her where he hid his swill.
(We may buy her rum, but it makes us ill.)
"""

I55 = I55.replace('\n', ' ')
I55 = ''.join([c for c in I55 if c.isalpha() or c == ' '])
words = [w.upper() for w in I55.split()]
n = len(words)

# A=B+C
# A+B=C
if False:
    for i in range(n):
        total = words[i]
        total_str = words[i]
        for j in range(i+1, n):
            if total == words[j]:
                print(f'{total_str}={words[j]}')
            total = addWords(total, words[j])
            total_str = f'{total_str}+{words[j]}'
    for i in range(n-1):
        target = words[i]
        total = words[i+1]
        total_str = words[i+1]
        for j in range(i+2, n):
            total = addWords(total, words[j])
            total_str = f'{total_str}+{words[j]}'
            if total == target:
                print(f'{target}={total_str}')

ALPHABET_IDX = {c:i for i,c in enumerate(ALPHABET)}
def add89(A,B,do_add):
    # Is it an error that this is 0-indexed instead of 1-indexed?
    ret = []
    for i in range(max(len(A), len(B))):
        ai = ALPHABET_IDX[A[i%len(A)]]
        bi = ALPHABET_IDX[B[i%len(B)]]
        ci = ai+bi if do_add else ai-bi
        while ci < 0:
            ci += 89
        while ci >= 89:
            ci -= 89
        ret.append(ALPHABET[ci])
    return ''.join(ret)
assert add89('A','ADD',True) == 'KNN'

#BURIED=LIQUOR+PLAN
#AGHAST+BASELY=CHAFES
#SIP=AYE+JAR+HIS
#BUY=HER+RUM+BUT

solution = 'buried=liquor+plan;aghast+basely=chafes;sip=aye+jar+his;buy=her+rum+but'
D55 = advance(D54)
D55 = add89(D55, solution, False)
# print(D55,end='')
# The rest of the story has been enciphered by adding, to its original plaintext, the answer to this puzzle, formatted as previously (e.g., "when+my=dearest;makes-though=i") -- and wrapping, of course, not at twenty-six but at eighty-nine. (And so, recalling our eighty-nine-character alphabet's alphabetical order, you will want to keep in mind that, for the purposes of deciphering, adding "A" to "ADD" gives not "BEE" but "KNN", and that "a" + "add" equals not "knn" but "){{". (For the purposes of the puzzle itself, of course, you, like Dimity and Leland, are still using the twenty-six-letter alphabet.))


# 56
eq(fromButterfly('Ultramarine heliotrope plum gold kiwi quartz silver, said the butterflies.'), 'careful [said][the][butterflies].')
eq(fromButterfly('Heliotrope plum gold, heliotrope silver silver, yellow kiwi, burgundy yellow quartz, yellow fuchsia heliotrope burgundy?'), 'are all of you okay?')
eq(fromButterfly('Yellow quartz plum, orange gold silver kiwi, kiwi gold gold silver orange, yellow emerald emerald.'), 'our self feels odd.')
eq(fromButterfly('Indigo violet gold, quartz violet, azure yellow silver orange indigo gold plum orange, heliotrope plum gold, quartz violet, azure gold emerald gold ultramarine fuchsia gold emerald, noted the butterflies.'), 'the uh bolsters are uh bedecked [noted][the][butterflies].')
eq(fromButterfly('Yellow quartz plum, orange gold silver kiwi, orange jet yellow fuchsia gold, indigo violet heliotrope indigo.'), 'our self spoke that.')
eq(fromButterfly('Indigo violet heliotrope indigo, azure heliotrope kiwi kiwi silver gold orange, yellow quartz plum, orange gold silver kiwi, indigo yellow yellow, admitted the butterflies.'), 'that baffles our self too [admitted][the][butterflies].')

def path(word):
    ret = []
    for c1,c2 in zip(word, word[1:]):
        i1 = ord(c1)-ord('a')+1
        i2 = ord(c2)-ord('a')+1
        i3 = i2-i1
        if i3 < 0:
            i3 += 26
        ret.append(chr(ord('a')+i3-1))
        #print(c1,c2,ret[-1])
    return ''.join(ret)
def pathInverse(word):
    # find word whose path is x
    ans = []
    for c1 in string.ascii_lowercase:
        opt = [c1]
        prev = ord(c1)-ord('a')+1
        for c in word:
            ic = ord(c)-ord('a')+1
            i2 = prev+ic
            if i2 > 26:
                i2 -= 26
            c2 = chr(i2+ord('a')-1)
            prev = i2
            opt.append(c2)
        opt = ''.join(opt)
        if opt in WORDS:
            ans.append(opt)
    return ans

assert path('veil') == 'idc'
assert path('demo') == 'ahb'
assert path('glue') == 'eij'

"""
There is a word whose path's a word
Whose path's a word whose path's a letter;
It's one that every child has heard,
And means a place where things get wetter.
"""
# be
# c
w1 = 'c'
w2 = pathInverse('c')
# 'ad' 'be' 'or'
w2 = 'or'
#assert w2 == 'be', f'{w2=}'
w3 = pathInverse(w2)
# be -> gin
#w3 = 'gin'
# or -> pew
w3 = 'pew'
w4 = pathInverse(w3)
assert w4 == ['sink']

"""
A veil begins, we all agree,
At vee, then travels nine, four, three.

A demo's route is one, eight, two,
And five, nine, ten's the course of glue.

This quandary now you may illumine:
What word, pray tell, has path of cumin?
"""
# print(pathInverse('cumin'))
# knives
solution = 'knivessink'

D56 = add89(advance(D55), solution, False)
#print(D56,end='')

# 57
eq(fromButterfly('Navy gold, indigo plum quartz orange indigo, burgundy yellow quartz, said the butterflies.'), 'we trust you [said][the][butterflies].')
eq(fromButterfly('Violet heliotrope orange, indigo yellow, azure gold, kiwi yellow quartz plum, silver gold indigo indigo gold plum orange, silver yellow lavender turquoise, said the butterflies'), 'has to be four letters long [said][the][butterflies]')
eq(fromButterfly('Indigo yellow, turquoise gold indigo, yellow quartz indigo, turquoise yellow, indigo violet plum yellow quartz turquoise violet, agreed the butterflies.'), 'to get out go through [agreed][the][butterflies].')
eq(fromButterfly('Yellow violet, turquoise yellow yellow emerald, navy gold silver silver, emerald yellow lavender gold, congratulated the butterflies'), 'oh good well done [congratulated][the][butterflies]')

I57 = """
Cub reporter Ivy Kildare, almost too late to see the beheading, arrived breathless by bike.

"Lad," Prince Thaddeus was saying, "when you are ready, and have taken aim, you may, at will -- fire."

"Of rifles however no sign," puzzled Ivy's pen.

"Oof!" cried the condemned man, though the blow fell upon his nape no more heavily than a stone of hail.

"Ax isn't sharp," feebly muttered the royal executioner (who, no lad, had been salvaged from superannuation for this job) as the frenzied crowd began to boo.

"Rub it on the whetstone," hissed the royal cremator, "or stand there like a fool and gawp!"

"Do hurry," whispered the royal urn-keeper, polishing the urn.

"Tad," pleaded the doomed man (for he would not call the prince, his former lover, "Sire").

"Be a pal and get me out of this jam."

He looked up into the prince's eyes, and the prince looked down into his.

("Me a jam and get be out of this pal," hastily jotted Ivy.)

"My will is firm," declared the prince at last, and grandiosely turned away, while silently imploring his heart not to break, not to break, not yet.
"""
import z3
L = I57.splitlines()
L = [line for line in L if len(line) > 0]
V = {}
for c in string.ascii_lowercase:
    V[c] = z3.Int(c)
assert len(V) == 26
S = z3.Solver()
S.add(V['p'] == 1)
S.add(V['o'] == 2)
S.add(V['e'] == 3)
for c in V:
    S.add(z3.And(1<=V[c], V[c]<=26))
for c1 in V:
    for c2 in V:
        if c1 != c2:
            S.add(V[c1] != V[c2])

def modelToAlphabet(model):
    RET = ['?' for _ in range(26)]
    for d in model.decls():
        v = model[d].as_long()-1
        assert RET[v] == '?'
        RET[v] = d.name()
    return ''.join(RET)

import z3
for line in L:
    letters = [c.lower() for c in line if c.isalpha() or c==' ']
    words = (''.join(letters)).split()
    start = words[0]
    end = words[-1]
    assert len(start) == len(end)-1
    #print(f'{start=} {end=}')
    for i,(c1,c2) in enumerate(zip(end, end[1:])):
        # c2-c1 == s
        s = start[i]
        S.add(z3.Or(V[c2] == V[c1] + V[s], V[c2]+26 == V[c1]+V[s]))
        #print(f'{c2} = {c1} + {s}')
        #print(modelToAlphabet(S.model()))
assert S.check() == z3.sat
solution = modelToAlphabet(S.model())

#And on the back of the cushion, Dimity found this poem:

"""
This story has peculiar underpinnings:
The paths of all its ends are its beginnings.

It comes from far-off Turvyland, where trees
Grow birds, pears fly, and, instead of ABC's,
The children learn by heart their POE's.
"""
# Beneath it were twenty-six embroidered underscores -- or blanks, the first three of which had been filled with the handstitched letters 'P', 'O', and 'E'.
# The rest of the story has been enciphered by adding to its plaintext the last twenty-three letters of the Turvylandish alphabet, in order, lowercase.
solution = solution[3:]

D57 = add89(advance(D56), solution, False)
#print(D57,end='')

# 58
eq(fromButterfly('Gold lavender emerald orange, heliotrope lavender emerald, orange indigo heliotrope plum indigo orange, yellow kiwi, orange gold lavender indigo gold lavender ultramarine gold orange, jet gold plum violet heliotrope jet orange, suggested the butterflies.'), 'ends and starts of sentences perhaps [suggested][the][butterflies].')
eq(fromButterfly('Burgundy gold heliotrope violet, burgundy yellow quartz, gold ultramarine violet yellow, yellow quartz plum, orange gold silver kiwi.'), 'yeah you echo our self.')
eq(fromButterfly('Indigo violet gold, navy heliotrope silver silver orange, ultramarine yellow lavender indigo plum heliotrope ultramarine indigo, said the butterflies agitatedly.'), 'the walls contract [said][the][butterflies][agitatedly].')
eq(fromButterfly('Emerald heliotrope lavender turquoise gold plum, orange indigo heliotrope silver fuchsia orange, quartz orange!'), 'danger stalks us!')
eq(fromButterfly('Orange gold navy, plum heliotrope indigo violet gold plum, said the butterflies, returning.'), 'sew rather [said][the][butterflies] [returning].')
eq(fromButterfly('Navy gold, kiwi yellow quartz lavender emerald, lavender gold gold emerald silver gold, heliotrope lavender emerald, indigo violet plum gold heliotrope emerald.'), 'we found needle and thread.')
eq(fromButterfly('Indigo violet gold, orange gold ultramarine yellow lavender emerald orange, plum quartz lavender, yellow quartz indigo!'), 'the seconds run out!')
M = {
    'violet': 'h',
    'gold': 'e',
    'silver': 'l',
    'yellow': 'o',
    'navy': 'w',
    'ultramarine': 'c',
    'xanthene': 'm',
    'lavender': 'n',
    'indigo': 't',
    'quartz': 'u',
    'lavender': 'n',
    'turquoise': 'g',
    'plum': 'r',
    'burgundy': 'y',
    'emerald': 'd',
    'daffodil': 'i',
    'heliotrope': 'a',
    'jet': 'p',
    'quartz': 'u',
    'wine': 'z',
    'orange': 's',
    'azure': 'b',
    'kiwi': 'f',
    'mauve': 'j',
    'fuchsia': 'k',
    'zucchini': 'v',
    'ruby': 'q',
    'copper': 'x',
}
msg = """Inavy goldH AkiwiVyellowEquartz
 lavenderEemeraldY Eindigo
 violetTgoldH Eazure yellow
HcopperE Mkiwi quartzK
silverIsilverT  yellowA
kiwiT  lavenderWgoldH
goldAemeraldTsilver
 goldW Eheliotrope
 lavenderAemeraldM
  indigoAviolet
Tplum gold
Iheliotrope
 emeraldA
 Vviolet
OgoldU
plumC
gold
H"""
for k,v in M.items():
    msg = msg.replace(k, v)
msg = ''.join([c for c in msg if c.isupper()])
#print(msg)
msg2 = 'OHYAHWEHOHMAHOMETultramarineplumheliotropejetOHMAYHEMOHHAVOCazureyellowsilversilveryellowultramarinefuchsiaorangeWHYOHWHYAYYIYIEEKkiwiquartzultramarinefuchsia!'
for k,v in M.items():
    msg2 = msg2.replace(k, v)
assert msg2 == 'OHYAHWEHOHMAHOMETcrapOHMAYHEMOHHAVOCbollocksWHYOHWHYAYYIYIEEKfuck!'
eq(fromButterfly('Navy gold, heliotrope plum gold, ultramarine heliotrope turquoise gold emerald, the butterflies observed to Thom.'), 'we are caged [the][butterflies][observed][to][Thom].')
eq(fromButterfly('Burgundy yellow quartz, silver yellow yellow fuchsia, heliotrope, emerald heliotrope azure, orange gold gold emerald burgundy, jet heliotrope silver, commiserated the butterflies -- who were themselves feeling not altogether hale.'), 'you look a dab seedy pal [commiserated][the][butterflies][--][who][were][themselves][feeling][not][altogether][hale].')
eq(fromButterfly('Navy gold, heliotrope plum gold, silver heliotrope azure gold silver gold emerald, kiwi silver quartz emerald emerald gold plum azure gold gold.'), 'we are labeled fludderbee.')

POEM = [
    "ikIo'dsIp-enl",
    "Ilovtsttomiins'yvuocihnee",
    "",
    "aleces",
    ",",
    "eothovolngavseprneiedo",
    "essne,put'tgIrf",
    "pobsa;dpsipsthh'ec",
    "lsogitlqo",
    "aiiks.n/ciae!fenoluu",
    "grpir",
    "",
    "e/dIhlnd/stshirs",
    "uItevelee",
    "iedpluneies,",
    "rgu,a", "nlirIlpcd,pifoyhppr", "", "e", "envpoikuaikfuhttio", "ioalt", "", "eiglepnle;ggfleh", "et/hhslse", "npdsoO!,k,mr", "/y/as", "gsgrlsewlcapf/T.Bl'", "", "eauiaunipIo/ulb", "lfBt.e", "", "ntpdliioyw/t", "rpiSt", "cs,,sunpgespelkerloe", "ki/f,pdbss;iaiehelmr", "ef,es", "Prscto;,/llntaeip;", "nromoho/tIelgodrfi/"]
# poem is columns. last character of each line is the bottom.
R = max(len(line) for line in POEM)
C = len(POEM)
G = [[' ' for _ in range(C)] for _ in range(R)]
for c,line in enumerate(POEM):
    for i,ch in enumerate(line):
        r = R-len(line)+i
        G[r][c] = ch
poem = []
for r in range(R):
    #print(''.join(G[r]))
    for c in range(C):
        if G[r][c]!=' ':
            poem.append(G[r][c])
poem = ''.join(poem)
poem = poem.replace('/', '\n')
poem = """
I love to stack things into piles,
Provoking, from observers, smiles.
I pile up coins and logs and things;
I pile up books and chicken wings;
I've piled up plates, toys, sand, and cups;
I've piled up piles and piled up ups!
I like to pile all sorts of stuff;
Of piling I can't get enough!
I like to pile things very high,
To forehead-height or height of sky.
By preference I'll pile up tall,
But will, if need requires, pile small.
Some piles, of course, are others' betters;
"""

x = []
for line in POEM:
    if len(line) == 0:
        x.append(' ')
    else:
        x.append(chr(len(line)+ord('a')-1))
#print(''.join(x))

solution = 'my favorite piles are piles of letters'
D58 = add89(advance(D57), solution, False)
#print(D58,end='')

# 59
eq(fromButterfly('Gold zucchini gold lavender, lavender yellow navy, navy gold, heliotrope plum gold, azure heliotrope kiwi kiwi silver gold emerald.'), 'even now we are baffled.')
eq(fromButterfly('Jet plum yellow lavender yellow quartz lavender, navy violet yellow, kiwi yellow plum gold plum quartz lavender orange, mauve?'), 'pronoun who foreruns j?')
eq(fromButterfly('Jet gold plum jet silver gold copper gold orange, quartz orange, heliotrope orange, navy gold silver silver.'), 'perplexes us as well.')

hint_59 = """
w
DK9gFJEg$J7%98 42r9 0r9#JLfAAr15ACHg$Lf2028ANr=g7A9A76f3AJ*g7A0#lH4#FJEH
""".strip()
assert add89(hint_59, "hint", False) == 'First try arranging the text to look, at least, a little more like poetry.'

I59 = """
weoei/iyetlP   yicioeeele- ;eieo  suwle svanslo hsirint dfosIplt senm t asca/tnseibiiiwrs;ec cluha,n cToioy  eersss.olptd tsrflta i/rhshAen ofa' h os/usoi cr eidhytmps co rin/gcsieoLmetuitsmyh isnoentuyrec  shpo yhlI'/hrn  amascyt tghs-ezave elewooarsg Zspe eyesevialias esmaetearsetiuora hjc I r p.oncsenlln  mmeal;orsee rlrlstmleayr gNeolo/udu; c agmfasdkl/rsem rylss eoywloibhdl ol.Gaveeprsl/detb uoye.iyvse.efu-  ;w r eluteC ceeml  ipo ilisr l/n e s/melltAahsr alsnoncmestgfvpgarb ab
""".strip()
while I59[0] != 'C':
    I59 = I59[1:]+I59[0]
L = []
line = []
for c in I59:
    if c.isupper():
        if len(line) > 0:
            L.append(''.join(line))
        line = [c]
    else:
        line.append(c)
L.append(''.join(line))
for line in L:
    for shift in [0]:
        new_line = []
        for c in line:
            if c.isalpha():
                if c.islower():
                    ci = (ord(c)+shift-ord('a'))%26
                    new_line.append(chr(ci+ord('a')))
                else:
                    ci = (ord(c)+shift-ord('A'))%26
                    new_line.append(chr(ci+ord('A')))
            else:
                new_line.append(c)
        #print(''.join(new_line))
#while not I59.startswith('hjc I'):
#    I59 = I59[1:]+I59[0]

#I59 = ''.join(reversed(list(I59)))
R = max(len(line) for line in L)
C = len(L)
G = [[' ' for _ in range(C)] for _ in range(R)]
for c,line in enumerate(L):
    for i,ch in enumerate(line):
        r = i #R-len(line)+i
        G[r][c] = ch
solution = []
for r in range(R):
    solution.extend(G[r])
solution = ''.join(solution)
solution = solution.replace('/', '\n')
solution = "calling your critics benighted old fools."
D59 = add89(advance(D58), solution, False)
# print(D59,end='')

# 60
eq(fromButterfly('Turquoise yellow plum turquoise gold yellow quartz orange gold plum,'), 'gorgeouser ')
eq(fromButterfly('Yellow quartz plum, jet silver gold heliotrope orange quartz plum gold.'), 'our pleasure.')
eq(fromButterfly('Violet yellow navy, jet plum yellow turquoise plum gold orange orange, lavender yellow navy? wondered the butterflies.'), 'how progress now?[wondered][the][butterflies].')
eq(fromButterfly('Yellow quartz plum, zucchini gold plum burgundy, yellow navy lavender, ruby quartz gold plum burgundy, muttered the butterflies.'), 'our very own query [muttered][the][butterflies].')

"""
My dearest Mung Bean,

It is ex(h)ilarating how chang(e)able the we(a)ther is of late! Right now, the windy sleet buffets this old cas(t)le's walls, filling me with su(b)tle fears and doubts; the scudding clouds cause the moon to wink in morse code like an ignis fatu(u)s, and the tossing silhoue(t)tes of the trees seen through my window are like han(d)some dancing demons.

You must think my fancifulness humor(o)us. Perhaps i(n)deed you find yourself wondering how you came to be commi(t)ted to such a silly dum(b)bell! Well, Hughie, if you were here with your head on my sho(u)lder, you'd remember, I reckon!

But then maybe you would find yourself emba(r)rassed by my present inebriation. Yes, Hughbert, I have been drinking and am in a state of drunke(n)ness! Nevertheless, no amount of intoxication, I am convinced, could ever hamper or dampen our rappor.

Sending you many wimsical kisses as I return to my daiquris,

Yours lovingly,
Suze

I think I mispelled that. P.S.
"""
# heat but dont burn this

eq(fromButterfly('Navy violet yellow, navy yellow quartz silver emerald, emerald yellow lavender, azure gold?'), 'who would don be?')

"""
If Ace and Cow convene at Bin,
And Crab and Oven join at Itch,
And Yuks and Magi flock at Skin,
Two friends will meet at Jokes -- but which?
"""
def avgWords(a,b):
    c = []
    for i in range(len(a)):
        ai = ord(a[i])-ord('a')
        bi = ord(b[i])-ord('a')
        assert (ai+bi)%2==0
        ci = (ai+bi)//2
        c.append(chr(ord('a')+ci))
    return ''.join(c)
assert avgWords('ace', 'cow') == 'bin'
assert avgWords('crab', 'oven') == 'itch'
assert avgWords('yuks', 'magi') == 'skin'
assert avgWords('hides', 'lures') == 'jokes'

mids = [ord(c)-ord('a') for c in 'jokes']
solution = 'cigar, quoit'
if solution is None:
    for d0 in range(13):
        a0 = mids[0]-d0
        b0 = mids[0]+d0
        if 0<=a0<=b0<26:
            for d1 in range(13):
                a1 = mids[1]-d1
                b1 = mids[1]+d1
                if 0<=a1<=b1<26:
                    for d2 in range(13):
                        a2 = mids[2]-d2
                        b2 = mids[2]+d2
                        if 0<=a2<=b2<26:
                            for d3 in range(13):
                                a3 = mids[3]-d3
                                b3 = mids[3]+d3
                                if 0<=a3<=b3<26:
                                    for d4 in range(13):
                                        a4 = mids[4]-d4
                                        b4 = mids[4]+d4
                                        if 0<=a4<=b4<26:
                                            a = ''.join([chr(c+ord('a')) for c in [a0,a1,a2,a3,a4]])
                                            b = ''.join([chr(c+ord('a')) for c in [b0,b1,b2,b3,b4]])
                                            if a in WORDS and b in WORDS:
                                                print(a,b,d0,d1,d2,d3,d4)
D60 = add89(advance(D59), solution, False)
#print(D60,end='')

# 61
eq(fromButterfly('Yellow plum, emerald gold silver heliotrope burgundy, heliotrope lavender emerald, jet burgundy silver yellow lavender, plum gold lavender emerald gold wine zucchini yellow quartz orange.'), 'or delay and pylon rendezvous.')
eq(fromButterfly('Heliotrope emerald emerald plum gold orange orange, quartz orange, heliotrope orange, kiwi silver quartz emerald emerald gold plum azure gold gold.'),'address us as fludderbee.')
eq(fromButterfly('Navy gold, violet heliotrope plum azure yellow plum, violet yellow plum emerald gold orange, yellow kiwi, orange ruby quartz heliotrope silver silver burgundy, orange ruby quartz heliotrope azure azure silver gold plum orange, burgundy gold orange, said the butterflies. Yellow kiwi kiwi, heliotrope lavender emerald, yellow lavender, heliotrope lavender burgundy navy heliotrope burgundy.'), 'we harbor hordes of squally squabblers yes [said][the][butterflies].off and on anyway.')
eq(fromButterfly('Violet yellow navy, emerald yellow, navy gold, kiwi plum gold gold, violet gold plum?'), 'how do we free her?')

hint = "/%D6#B7DEgD67#$5fA36f2$K9gE63A0F/#lG#gF9*gE6/595O2$K9gB27%2J=63r4$lL_#l4_%BL*8M"
assert add89(hint, "hint", False) == 'carefully reread the last sentence of the second-last paragraph of the chapter.'
# But, aside from the seemingly random heterogeneity of the times they displayed, they all appeared to be identical: hundreds of plain round analog clocks whose twenty-four hours were marked with Roman numerals (and a "0" for midnight).
# Roman Numerals!

I61 = """
Though I prefer to sleep in, I get woken by the neighbor's stupid rooster no later than this (in winter; in June it's even worse): 06:15

When I have my lunch (liver w/ onions or a burger w/ the fixings are two faves): 12:30

Last night I started cooking supper at this time exactly: 18:15

I will climb into bed with a dull book (to zonk out to): 23:55

In the wee hours I wake; I peer at the clock, but haven't the faintest hypothesis as to what the figures signify. When is this? Where is this? What is happening? Who is this, even, asking or trying to answer these questions? I (if it is not an untruth to utter that pronoun) appear to be a hazy hunk of nothingness wafting without purpose in an inky opaqueness so infinite that this thing I happen to be is too weak, too tiny, to probe or assess it. Terror saturates this nonentity's arteries. Gasping for air, I shriek:
""".strip()
L = I61.split('\n\n')
numerals = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
for line in L:
    x = []
    score = 0
    for c in line:
        if c.upper() in numerals:
            x.append(c)
            score += numerals[c.upper()]
    #print(line)
    #print(''.join(x), score)
solution = '03:04'
D61 = add89(advance(D60), solution, False)
# print(D61,end='')

# 62
"""
nA drwtehc ,'Ills rtki ehteed mu bna dedda
,iWhtn boelv reesn tou dnretsoo dyby uo
!    --bAarah moClwye ,T"ehR ci hiRav"l.
"""
# An ? ? ? ? ? and added
# ? ? sneer out ? ? on
eq(fromButterfly('Navy gold, kiwi gold gold silver, quartz lavender navy gold silver silver, said the butterflies.'), 'we feel unwell [said][the][butterflies].')
eq(fromButterfly('Lavender gold plum yellow, jet silver quartz orange, mauve quartz lavender yellow, orange jet gold silver silver gold emerald, yellow lavender gold, kiwi yellow quartz plum, yellow lavender gold, emerald yellow wine gold lavender, yellow lavender gold, violet quartz lavender emerald plum gold emerald, stammered the butterflies periphrastically. Orange jet gold silver silver gold emerald, navy violet yellow silver gold, turquoise plum yellow quartz jet, yellow kiwi, yellow emerald emerald, jet silver quartz orange, lavender yellow lavender yellow emerald emerald, lavender yellow lavender wine gold plum yellow gold orange.'), 'nero plus juno spelled one four one dozen one hundred [stammered][the][butterflies][periphrastically].spelled whole group of odd plus nonodd nonzeroes.')
eq(fromButterfly('Navy gold, jet plum yellow jet yellow quartz lavender emerald gold emerald, orange yellow, yellow lavender silver burgundy, lavender yellow navy!'), 'we propounded so only now!')
eq(fromButterfly('Kiwi yellow quartz plum, said the butterflies.'), 'four [said][the][butterflies].')
eq(fromButterfly('Jet plum yellow jet gold plum silver burgundy, jet gold plum jet silver gold copper kiwi quartz silver, said the butterflies.'), 'properly perplexful [said][the][butterflies].')

I62 = """
Dear Hugh,

At midnight, I have been trying to fix things in my mind.

Counting up things ... my excuses, my sins, my shortsightednesses, my anxieties, my wounds, my anguish, my former mistakes ... Counting up exactly my many EX-SLIP-UPs.

Hoping you're not unable to forgive
your
Suzi
"""
I62 = I62.replace('\n', ' ')
I62 = ''.join([c for c in I62 if c.isalpha() or c==' '])
C = Counter(I62.lower())
x = []
for c in 'exslipup':
    x.append(string.ascii_lowercase[C[c]-1])
assert ''.join(x) == 'rescueme'

solution = 'rescue me'
D62 = add89(advance(D61), solution, False)
#print(D62,end='')

# 63

WORDS = set([w.lower() for w in open("/usr/share/dict/words").read().splitlines()])
U = string.ascii_uppercase
OPTS = {}
for c in ['A', 'B', 'C', 'D', 'E', 'F', 'G']:
    OPTS[c] = [c]
    i = U.index(c)
    while i+7 < 26:
        i += 7
        OPTS[c].append(U[i])

I = """
BF|EGFEDE,|BAEG|B|GEED|BF,|EAFE,
FABE|EAAGEECEGF,|EBCD|EGDFBEE:
BF|B'AE,|FAD|FAAEE|BBFA|DEAEAG,|FADE
A|AEDEE|FA|BAGDED|AF,|EGDBDBEED|...?
""".strip()
for line in I.splitlines():
    words = line.split('|')
    for word in words:
        word_opts = []
        all_opts = []
        last = ''
        if word[-1] in [',', ':']:
            last = word[-1]
            word = word[:-1]
        c_opts = [OPTS.get(c, [c]) for c in word]
        for chars in itertools.product(*c_opts):
            opt = (''.join(chars)).lower()
            if opt in WORDS:
                word_opts.append(opt)
            else:
                all_opts.append(opt)
        #print(word+last, word_opts if len(word_opts) > 0 else all_opts)
    #print('\n')

solution = "It enters, when I need it, late,\nThis evanescent, sick surmise:\nIf I've, for those with reason, made\nA verse to wonder at, surprised ...?"
D63 = add89(advance(D62), solution, False)
#print(D63,end='')

# 64
eq(fromButterfly('Burgundy yellow quartz, gold copper jet plum gold orange orange, burgundy yellow quartz plum orange gold silver kiwi, orange quartz jet gold plum azure silver burgundy.'), 'you express yourself superbly.')

I2 = """
IT|ENTERS,|WHEN|I|NEED|IT,|LATE,
THIS|EVANESCENT,|SICK|SURMISE:
IF|I'VE,|FOR|THOSE|WITH|REASON,|MADE
A|VERSE|TO|WONDER|AT,|SURPRISED|...?
""".strip()
prev = None
shape = []
for i,c in enumerate(I2):
    if c.isalpha() and c.isupper():
        ci = ord(c)-ord('A')+1
        if prev is not None:
            shape.append(ci-prev)
        prev = ci

#IT|ENTERS,|WHEN|I|NEED|IT,|LATE,
#THIS|EVANESCENT,|SICK|SURMISE:
#IF|I'VE,|FOR|THOSE|WITH|REASON,|MADE
#A|VERSE|TO|WONDER|AT,|SURPRISED|...?
#"=10,9,8,7,6,5,4,3,2,1."
# "Though we have other reasons to suppose 'need' and 'late'," said Socksy, her eye-cameras joggling playfully.
# "But we do not have other reasons for supposing it 'wonder'."
# ABCDEFGABC
# 0123456789
# BACBAGFEDCB



I = """
DEFAAE|DAGD|AAF|BAEG|FEA-EBCD|EBFAG|GDBGE;
FAAF|BEEE-AEDEED|DGFFBAG|EEEE|FBGAF|BGGCA|DAGD|CABGE.
ABE|BEABE|AFF|BDBGG|FADFA|AB!E|AGD|GGA!E|AF|BABG;
FAAGGA|EAFEFBFEE|ABCFBFE|EAGGA|--|BF|FEEFA|DEFABG!
""".strip()
for line in I.splitlines():
    line = line.replace('-', '|')
    words = line.split('|')
    for word in words:
        if not word:
            continue
        word_opts = []
        all_opts = []
        last = ''
        if word[-1] in [',', ':', '!',';','.']:
            last = word[-1]
            word = word[:-1]
        c_opts = [OPTS.get(c, [c]) for c in word]
        for chars in itertools.product(*c_opts):
            opt = (''.join(chars)).lower()
            if opt in WORDS:
                word_opts.append(opt)
            else:
                all_opts.append(opt)
        #print(word+last, word_opts)
    #print('\n')

#A = 1, 8, 15, 22 → A, H, O, V
#B = 2, 9, 16, 23 → B, I, P, W
#C = 3, 10, 17, 24 → C, J, Q, X
#D = 4, 11, 18, 25 → D, K, R, Y
#E = 5, 12, 19, 26 → E, L, S, Z
#F = 6, 13, 20 → F, M, T
#G = 7, 14, 21 → G, N, U

#remove|your|hat|when|tea-sick|simon|grins;
#that|well-versed|ruffian|else|might|punch|your|chins.
#his|blows|oft|bring|forth|ow!s|and|ugh!s|of|pain;
#though|sometimes|victims|laugh|--|if|teeth|remain!

# If you need a hint, consider the fact that FEG|BEGE|GBGE|BEGE|EBGAF|BEGE|EEAEG|BEGE|EBC|BEGE|FBAE|BEGE|FAGD|BEGE|FADEE|BEGE|FBA|BEGE|AGE|ECGAEE|FBFFD-FBAE.
hint = "FEG|BEGE|GBGE|BEGE|EBGAF|BEGE|EEAEG|BEGE|EBC|BEGE|FBAE|BEGE|FAGD|BEGE|FADEE|BEGE|FBA|BEGE|AGE|ECGAEE|FBFFD-FBAE"
       #ten|plus|nine|plus|eight|plus|seven|plus|six|plus|five|plus|four|plus|three|plus|two|plus|one|equals|fifty-five

hint = "AE|EEFFEDE|CAG|BE|GAFEE,|GGFBEDE|CAG|BE|EAGGDE"
       #as|letters|can|be|notes,|numbers|can|be|sounds

solution = "2612400053"
D64 = add89(advance(D63), solution, False)
#print(D64,end='')

# 65
eq(fromButterfly('Violet yellow jet gold silver gold orange orange silver burgundy, lavender yellow lavender jet silver quartz orange orange gold emerald, yellow quartz plum orange gold silver kiwi.'), 'hopelessly nonplussed ourself.')
eq(fromButterfly('Burgundy yellow quartz, jet yellow lavender emerald gold plum, jet plum yellow kiwi yellow quartz lavender emerald silver burgundy, orange quartz plum gold, gold lavender yellow quartz turquoise violet, said the butterflies.'), 'you ponder profoundly sure enough [said][the][butterflies].')
eq(fromButterfly('Yellow quartz plum orange gold silver kiwi orange, orange quartz kiwi kiwi gold plum gold emerald, azure gold silver silver burgundy kiwi quartz silver orange, yellow kiwi, emerald yellow silver yellow plum, admitted the butterflies.'), 'ourselfs suffered bellyfuls of dolor [admitted][the][butterflies].')

def numberToString(n):
    """
    Convert a number to its spelled-out form (no spaces/hyphens, uppercase).
    Uses the British/formal convention with "AND" after hundreds.

    Examples:
        1 -> "ONE"
        86 -> "EIGHTYSIX"
        101 -> "ONEHUNDREDANDONE"
        2000000 -> "TWOMILLION"
    """
    if n == 0:
        return "ZERO"

    ones = ["", "ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN", "EIGHT", "NINE",
            "TEN", "ELEVEN", "TWELVE", "THIRTEEN", "FOURTEEN", "FIFTEEN", "SIXTEEN",
            "SEVENTEEN", "EIGHTEEN", "NINETEEN"]
    tens = ["", "", "TWENTY", "THIRTY", "FORTY", "FIFTY", "SIXTY", "SEVENTY", "EIGHTY", "NINETY"]

    def below_hundred(num):
        if num < 20:
            return ones[num]
        elif num < 100:
            return tens[num // 10] + ones[num % 10]
        return ""

    def below_thousand(num):
        if num < 100:
            return below_hundred(num)
        else:
            hundreds_part = ones[num // 100] + "HUNDRED"
            remainder = num % 100
            if remainder == 0:
                return hundreds_part
            else:
                return hundreds_part + "AND" + below_hundred(remainder)

    result = ""

    # Handle billions
    if n >= 1_000_000_000:
        result += below_thousand(n // 1_000_000_000) + "BILLION"
        n %= 1_000_000_000

    # Handle millions
    if n >= 1_000_000:
        result += below_thousand(n // 1_000_000) + "MILLION"
        n %= 1_000_000

    # Handle thousands
    if n >= 1000:
        result += below_thousand(n // 1000) + "THOUSAND"
        n %= 1000

    # Handle remainder
    if n > 0:
        # Add "AND" if we already have higher units and remainder is < 100
        if result and n < 100:
            result += "AND"
        result += below_thousand(n)

    return result

assert numberToString(1) == 'ONE'
assert numberToString(86) == 'EIGHTYSIX'
assert numberToString(101) == 'ONEHUNDREDANDONE'
assert numberToString(2000000) == 'TWOMILLION'

def decodeFraction(S):
    if S == "'":
        return S
    assert S.count('/') == 1, f'{S=}'
    num,den = S.split('/')
    num,den = int(num),int(den)
    num -= 1
    den_str = numberToString(den)
    assert num < len(den_str), f'{num=} {den=} {den_str=}'
    return den_str[num]
eq(decodeFraction('3/1'), 'E')

def decodeWord(S):
    ans = []
    letters = S.split(' + ')
    for letter in letters:
        ans.append(decodeFraction(letter))
    return ''.join(ans)

eq(decodeWord("3/1 + 9/86 + 11/101 + 4/2000000"), "EXAM")

def decodeLine(S):
    if len(S) == 0:
        return ''
    end = ''
    if S.endswith(' ?'):
        S = S[:-2]
        end = ' ?'
    if S.endswith(' ;'):
        S = S[:-2]
        end = ' ;'
    if S.endswith(' !'):
        S = S[:-2]
        end = ' !'
    ans = []
    for word in S.split(','):
        ans.append(decodeWord(word))
    return ' '.join(ans) + end


I = """
21/458 + 1/14, 1/591 + 15/645 + 6/487 + 9/504, 21/521 + 22/575, 1/460 + 6/41 + 7/813 + 17/213, 2/679 + 16/861, 18/415 + 6/842 + 4/472 + 4/526 + 9/219, 2/444 + 1/408, 5/802 + 16/403 + 9/956 + 2/786 + 9/685
15/299 + 22/836, 1/317 + 23/883 + 9/480 + 4/591 + 2/762, 3/259 + 1/500, 9/102 + 20/158 + 22/548 + 19/784 + 5/87 + 18/252, 22/795, 7/44 + 8/266, 10/78 ?

2/896 + 16/651, 1/308 + 7/42 + 15/641, 3/210 + 3/59, 17/651 + 2/286 + 21/414 + 4/12 + 22/697 + 9/238, 2/671 + 1/758, 22/393 + 2/12 + 22/434, 22/934 + 18/859, 17/147 + 15/602 + 1/183
20/146 + 22/727, 8/74 + 3/264 + 6/938 + 10/367, 3/251 + 14/147, 1/56 + 15/118 + 15/943 + 1/336 + 20/422, 22/833, 22/891 + 24/424, 8/54 ?

2/524 + 20/455, 18/857 + 2/87 + 18/373 + 14/686, 21/184 + 23/375, 20/948 + 8/39 + 23/368 + 5/462 + 27/378, 2/994 + 1/665, 23/752 + 3/10 + 19/248, 1/116 + 14/148, 19/492 + 10/486 + 7/449
2/903 + 15/979, 21/175 + 22/692 + 18/314 + 8/267, 3/258 + 1/524, 18/950 + 21/452 + 9/264 + 18/809 + 6/74 + 18/251, 6/8702199, 1/109 + 10/725, 8/823 ?

17/704 + 4/85, 6/7253130 + 2/599 + 20/296 + 17/166 + 4/471 + 10/408 + 21/996 + 14/116, 4/1251199 + 22/174 + 16/185 + 2/330, 5/45 + 21/662 + 6/566 + 8/646, 17/150 + 2/17 + 20/946 + 5/897 + ' + 19/257, 12/418, 4/2735886277 + 9/595 + 9/633 + 9/281 + 1/0 + 9/207 ;
20/796 + 4/257 + 21/998, 12/955 + 19/507 + 16/367 + 22/922 + 22/647 + 8/141 + 15/474, 2/265 + 17/934 + 18/512 + 17/711, 4/6882698185 + 21/928, 1/421 + 1/159 + 6/929 + 6/287 + 8/997, 20/242 + 15/260 + 5/90 + 9/68, 4/375 + 13/371 + 1/634 + 20/415 ;

12/909, 6/3096154602 + 12/428 + 4/2849747819 + 1/815, 2/229 + 17/745 + 6/946 + 17/212 + 8/994, 4/887 + 13/770 + 9/528 + 14/442 + 4/12 + 20/850, 16/158 + 13/704 + 2/957 + 16/511, 15/931 + 3/273, 15/560 + 9/656 + 1/830
2/427 + 24/187 + 9/277 + ' + 1/68, 2/460 + 8/306 + 4/501, 1/344 + 16/527 + 15/204, 17/159 + 6/827 + 10/34 + 24/845 + 4/358, 11/633 + 8/605 + 9/657, 17/347, 7/467, 26/783 !
""".strip()

hint = "18/556 + 22/391 + 3/221, 4/6239577959 + 13/313 + 8/581, 18/912 + 2/848 + 17/254 + 19/485 + 15/611 + 23/271, 4/2270709097 + 13/809 + 4/1803027605 + 20/363 !"
eq(decodeLine(hint), 'TOO BAD LITTLE BABY !')

for line in I.split('\n'):
    #print(decodeLine(line))
    pass

solution = 'gtn'
D65 = add89(advance(D64), solution, False)
# print(D65,end='')

# 66
eq(fromButterfly('Orange violet gold gold plum, yellow emerald emerald lavender gold orange orange, said the butterflies.'), 'sheer oddness [said][the][butterflies].')
eq(fromButterfly('Wine gold plum yellow, jet silver quartz orange, lavender yellow lavender wine gold plum yellow gold orange, orange jet gold silver silver gold emerald, emerald yellow, violet yellow quartz orange gold, azure gold gold orange, emerald gold gold orange, gold kiwi kiwi orange, jet silver quartz orange, orange yellow, yellow lavender!'), 'zero plus nonzeroes spelled do house bees dees effs plus so on!')
eq(fromButterfly('Azure silver yellow yellow emerald burgundy, violet gold silver silver, the butterflies groused. Yellow quartz plum orange gold silver kiwi, jet plum yellow jet yellow orange gold emerald, orange yellow, azure gold kiwi yellow plum gold, violet gold plum!'), 'bloody hell [the][butterflies][groused].ourself proposed so before her!')
eq(fromButterfly('Orange violet gold emerald, yellow kiwi, burgundy yellow quartz, the butterflies averred, yellow quartz plum orange gold silver kiwi orange, azure gold, violet yellow azure azure silver gold emerald.'), 'shed of you [the][butterflies][averred] ourselfs be hobbled.')

I = """
The Logic Teacher's Lament

Four students -- differently rude,
Loud, slack, and dumb -- my peace preclude.

The rudest's louder than the slackest;
The slackest's dumber than the rudest;
The second slackest's ruder than the second loudest.
Of logic teachers, I'm the beatenest and bowedest.

The loudest's slacker than the dumbest;
The dumbest's ruder than the loudest;
The second dumbest's louder than the second slackest.
Of logic teachers' dispositions, mine is blackest.

The second rudest's not the dumbest.
Of logic teachers, I'm the glummest.
"""
# Let the students be A B C D.
# Let R(A) = the rudeness of A, from 1 to 4.
# Let L(A) = the loudness of A, from 1 to 4.
# Let S(A) = the slackness of A, from 1 to 4.
# Let D(A) = the dumbness of A, from 1 to 4.
# WLOG we can assume D(A)=1, D(B)=2, D(C)=3, D(D)=4.

# We can conclude R(A)=3.
# Let X be the student with R(X)=4. L(X)=1. X in [B,C,D].

# Let RI:{1,2,3,4}->{A,B,C,D}(1) = the student with rudeness 1, and similary for LI, SI, DI.
# We have DI(1)=A, DI(2)=B, DI(3)=C, DI(4)=D.
# The clues are:
# L(RI(1)) < L(SI(1))
# D(SI(1)) < D(RI(1))
# R(SI(2)) < R(LI(2))
# S(X) < S(A)
# L(B) > L(SI(2))

# S(X) in [1,2,3]
# S(A) in [2,3,4]

# COMPLETE
# R2 != D1
# R(A) > R(LI(1))

STUDENTS = ['A', 'B', 'C', 'D']
R = ['D', 'C', 'A', 'B']
L = ['B', 'A', 'D', 'C']
S = ['C', 'D', 'B', 'A']
D = ['A', 'B', 'C', 'D']
if False:
    # earlier = more
    for R in itertools.permutations(STUDENTS):
        for L in itertools.permutations(STUDENTS):
            for S in itertools.permutations(STUDENTS):
                D = STUDENTS
                LOUD = {c: i for i,c in enumerate(L)}
                DUMB = {c: i for i,c in enumerate(D)}
                RUDE = {c: i for i,c in enumerate(R)}
                SLACK = {c: i for i,c in enumerate(S)}
                if not (LOUD[R[0]] < LOUD[S[0]]):
                    continue
                if not (DUMB[S[0]] < DUMB[R[0]]):
                    continue
                if not (RUDE[S[1]] < RUDE[L[1]]):
                    continue
                if not (SLACK[L[0]] < SLACK[D[0]]):
                    continue
                if not (RUDE[D[0]] < RUDE[L[0]]):
                    continue
                if not (LOUD[D[1]] < LOUD[S[1]]):
                    continue
                if R[1] == D[0]:
                    continue
                print(R, L, S, D)

# "First Rudest". On its screen were three blanks: "______ Loudest", "______ Slackest", and "______ Dumbest". A blinking c
ans = []
for r in R:
    ranks = ['First', 'Second', 'Third', 'Fourth']
    ans.append(ranks[L.index(r)])
    ans.append(ranks[S.index(r)])
    ans.append(ranks[D.index(r)])
solution = ''.join(ans)
D66 = add89(advance(D65), solution, False)
# print(D66,end='')

# 67
I = """
Dear Hughie
This will probably be a short note today.
The fact is I feel a bit off-kilter
or imbalanced or lopsided this morning.
It is probably not much to worry about.
I know that if you were here I would feel centered!
Rest assured that is not a complaint.
I know we can't, because of your work, be
together all the time. That's just fine
with me, really. I cannot imagine being
in somebody's company day in day out.
Actually our penpalship satisfies
my every need (almost!). You see into me,
restoring my lost equilibrium, bringing relief.
Much love, your
Suzie xxo
""".strip()

L = I.splitlines()
C = max(len(l) for l in L)
R = len(L)
for l in L:
    extra = C - len(l)
    assert extra%2 == 0
    sp = extra//2
    row = []
    for c in range(C):
        if c < sp:
            row.append(' ')
        elif c < sp + len(l):
            row.append(l[c-sp])
        else:
            row.append(' ')
    assert len(row) == C
    #print(''.join(row))

# center each line and read down the middle
solution = 'helpmeiamcaptive'
D67 = add89(advance(D66), solution, False)
# print(D67,end='')

# 68
eq(fromButterfly('Yellow quartz plum orange gold silver kiwi, orange gold gold orange, violet quartz turquoise gold, yellow silver emerald, mauve quartz lavender turquoise silver gold, orange violet plum quartz azure azure gold plum burgundy, kiwi quartz lavender turquoise quartz orange, silver yellow turquoise orange, jet quartz emerald emerald silver gold orange, orange gold gold emerald kiwi silver quartz kiwi kiwi, reminisced the butterflies.'), 'ourself sees huge old jungle shrubbery fungus logs puddles seedfluff [reminisced][the][butterflies].')
eq(fromButterfly('Gold turquoise turquoise orange, azure plum yellow yellow emerald orange, jet plum yellow turquoise gold lavender burgundy, said the butterflies in a reverie.'), 'eggs broods progeny [said][the][butterflies][in][a][reverie].')
eq(fromButterfly('Kiwi plum yellow turquoise orange, gold gold silver orange, azure gold gold orange, silver yellow quartz orange gold orange, turquoise gold gold orange gold, turquoise quartz silver silver orange, turquoise plum yellow quartz orange gold orange, kiwi yellow copper gold orange, orange violet gold gold jet, violet gold emerald turquoise gold violet yellow turquoise orange, violet yellow plum orange gold orange, yellow copper gold lavender, azure quartz silver silver orange, emerald gold gold plum, said the butterflies.'), 'frogs eels bees louses geese gulls grouses foxes sheep hedgehogs horses oxen bulls deer [said][the][butterflies].')
eq(fromButterfly('Orange jet plum burgundy, azure yellow quartz lavender emerald gold plum orange, orange quartz jet jet silver gold, silver quartz lavender turquoise gold plum orange, yellow plum lavender gold plum burgundy, orange violet quartz kiwi kiwi silver gold plum orange, raved the butterflies.'), 'spry bounders supple lungers ornery shufflers [raved][the][butterflies].')
eq(fromButterfly('Violet yellow plum lavender gold emerald, orange lavender quartz kiwi kiwi silver gold plum orange, gold burgundy gold silver gold orange orange, turquoise yellow azure azure silver gold plum orange, violet quartz lavender turquoise plum burgundy, azure yellow plum gold plum orange, orange silver burgundy, jet quartz plum orange quartz gold plum orange!'), 'horned snufflers eyeless gobblers hungry borers sly pursuers!')
eq(fromButterfly('Kiwi gold silver silver, quartz lavender orange yellow plum plum burgundy, kiwi gold gold emerald gold plum orange, quartz jet yellow lavender, jet yellow yellow plum, kiwi gold gold azure silver gold, jet plum gold burgundy!'), 'fell unsorry feeders upon poor feeble prey!')
eq(fromButterfly('Lavender yellow emerald emerald silver gold orange, silver yellow jet jet gold emerald, orange violet gold silver silver orange, jet yellow jet jet gold emerald, azure yellow lavender gold orange, plum gold lavender emerald gold emerald, kiwi quartz plum, jet gold gold silver gold emerald, azure silver quartz azure azure gold plum, kiwi silver gold lavender orange gold emerald, azure silver yellow yellow emerald, orange violet gold emerald!'), 'noddles lopped shells popped bones rended fur peeled blubber flensed blood shed!')
eq(fromButterfly('Turquoise yellow plum gold, turquoise yellow plum gold, turquoise yellow plum gold! cried the butterflies.'), 'gore gore gore![cried][the][butterflies].')
eq(fromButterfly('Gold lavender emerald silver gold orange orange, orange yellow azure orange, burgundy gold silver jet orange, turquoise quartz plum turquoise silver gold orange, jet quartz silver gold orange, yellow kiwi, orange quartz kiwi kiwi gold plum gold plum orange!'), 'endless sobs yelps gurgles pules of sufferers!')
eq(fromButterfly('Kiwi yellow quartz silver, quartz lavender violet yellow lavender yellow plum kiwi quartz silver, emerald quartz jet gold plum burgundy, plum yellow turquoise quartz gold plum burgundy, plum yellow azure azure gold plum burgundy, jet silver quartz lavender emerald gold plum, violet gold silver silver!'), 'foul unhonorful dupery roguery robbery plunder hell!')


I = """
All through our girlhood, people never ceased to marvel at how unlike each other we all were, my five sisters and me. Well, certainly Anda, Taddy, Gillian, Leora, Elsay, and I, each born a
 year apart, had our own very different talents (one of us, for example, was a sublime singer); but we also cultivated individuality -- sometimes absurdly: we each slept in a different kin
d of pajamas, for example, and each of us took pains to wear a different hairstyle (one of them was a mullet!).

When we were young, my mother, because of a shortage of living space, built for us a big, beautiful, sextuple-decker bunk bed. I still remember how we would climb up or down to visit one another, and stay awake to all hours gabbing and chatting. Leora in particular was an insatiable gossip, and seemed always to be climbing up or down from her bunk to visit a sister. Even I sometimes, in my bunk with another sister, would get a kick from the sister below for talking too loud or too late!

If, as I recall:

-- the nine-year-old was next to (above or below) the girl who slept in polyester pajamas,
-- Taddy was next to the girl who slept in rayon pajamas,
-- the thirteen-year-old had to climb past one girl to visit the twelve-year-old,
-- the girl who slept in rayon was next to the girl who slept in polyester,
-- the girl who was a whiz at math was next to the girl who wore braids,
-- Taddy had to climb past one girl to visit the eleven-year-old,
-- the girl who ran like greased wind had to climb past one girl to visit the girl who had an astounding memory,
-- the girl who won every dance competition she ever entered climbed past two girls to visit the eleven-year-old,
-- the girl who wore braids was next to Elsay,
-- the math genius climbed past three of her sisters to visit the girl who slept in voile pajamas,
-- Elsay climbed past one girl to visit the math genius,
-- the eleven-year-old climbed past two sisters to visit the girl who wore her hair in a bob,
-- the nine-year-old climbed past two girls to visit the magician,
-- the girl who wore a chignon would climb past one sister to visit the girl who slept in cotton pajamas,
-- the girl who wore a chignon was next to the magician,
-- Gillian climbed past one girl to visit the girl whose gift was dancing,
-- the girl who wore an updo had to climb past two of her sisters to visit the girl who slept in rayon pajamas,
-- the fourteen-year-old climbed past one girl to visit the girl who wore a bob,
-- the girl who slept in cotton had to climb past one sister to visit the math whiz,
-- the twelve-year-old climbed past two girls to visit the girl who wore a chignon,
-- Taddy climbed past one girl to visit the girl who slept in sateen pajamas,
-- the nine-year-old was next to the girl who slept in linen pajamas,
-- the girl with the prodigious memory was next to Gillian,
-- the thirteen-year-old had to climb past one girl to visit the girl who slept in linen,
-- the eleven-year-old climbed past three of her sisters to visit the girl who could perform astonishing magic tricks,
-- the girl with the tremendous memory was next to the ten-year-old;
-- Anda had to climb past three girls to visit Leora, and
-- the girl who was a master magician climbed past two sisters to visit the girl who wore a ponytail,

then who was how old, slept in what bunk, wore what hairstyle, slept in what fabric, and boasted what talent?
"""
# The flavor text has an extra clue, "I" (Mildred) has a "sister below" i.e. "Mildred is not in the bottom bunk".
BUNKS = [1, 2, 3, 4, 5, 6]
NAMES = ["Anda", "Elsay", "Gillian", "Leora", "Mildred", "Taddy"]
AGES =  ["Nine", "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen"]
HAIR = ["Braids", "Bob", "Chignon", "Mullet", "Ponytail", "Updo"]
PAJAMAS = ["Cotton", "Linen", "Polyester", "Rayon", "Sateen", "Voile"]
TALENT = ["Dancing", "Magic", "Mathematics", "Memory", "Running", "Singing"]

# Each variable represents which bunk (1-6) that person/attribute is in
# Bunk 1 = bottom, Bunk 6 = top

# Names - which bunk is each person in?
Anda = z3.Int('Anda')
Elsay = z3.Int('Elsay')
Gillian = z3.Int('Gillian')
Leora = z3.Int('Leora')
Mildred = z3.Int('Mildred')
Taddy = z3.Int('Taddy')
names = [Anda, Elsay, Gillian, Leora, Mildred, Taddy]

# Ages - which bunk is each age in?
Nine = z3.Int('Nine')
Ten = z3.Int('Ten')
Eleven = z3.Int('Eleven')
Twelve = z3.Int('Twelve')
Thirteen = z3.Int('Thirteen')
Fourteen = z3.Int('Fourteen')
ages = [Nine, Ten, Eleven, Twelve, Thirteen, Fourteen]

# Hair - which bunk is each hairstyle in?
Braids = z3.Int('Braids')
Bob = z3.Int('Bob')
Chignon = z3.Int('Chignon')
Mullet = z3.Int('Mullet')
Ponytail = z3.Int('Ponytail')
Updo = z3.Int('Updo')
hair = [Braids, Bob, Chignon, Mullet, Ponytail, Updo]

# Pajamas - which bunk is each pajama type in?
Cotton = z3.Int('Cotton')
Linen = z3.Int('Linen')
Polyester = z3.Int('Polyester')
Rayon = z3.Int('Rayon')
Sateen = z3.Int('Sateen')
Voile = z3.Int('Voile')
pajamas = [Cotton, Linen, Polyester, Rayon, Sateen, Voile]

# Talents - which bunk is each talent in?
Dancing = z3.Int('Dancing')
Magic = z3.Int('Magic')
Mathematics = z3.Int('Mathematics')
Memory = z3.Int('Memory')
Running = z3.Int('Running')
Singing = z3.Int('Singing')
talents = [Dancing, Magic, Mathematics, Memory, Running, Singing]

s = z3.Solver()

# All variables must be in range 1-6
for v in names + ages + hair + pajamas + talents:
    s.add(v >= 1, v <= 6)

# Each category must be a permutation (all different bunks)
s.add(z3.Distinct(names))
s.add(z3.Distinct(ages))
s.add(z3.Distinct(hair))
s.add(z3.Distinct(pajamas))
s.add(z3.Distinct(talents))

# Helper functions
def next_to(a, b):
    """a and b are in adjacent bunks (differ by 1)"""
    return z3.Or(a - b == 1, b - a == 1)

def climbs_past_n(a, b, n):
    """a climbs past n girls to visit b means |a - b| = n + 1"""
    return z3.Or(a - b == n + 1, b - a == n + 1)

# Flavor text clue: Mildred ("I") has a sister below, so not in bottom bunk
s.add(Mildred != 6)
s.add(Leora != 6)
s.add(Leora != 1)

# CLUES from the puzzle (re-verified against original text):

# 1: the nine-year-old was next to (above or below) the girl who slept in polyester pajamas
s.add(next_to(Nine, Polyester))

# 2: Taddy was next to the girl who slept in rayon pajamas
s.add(next_to(Taddy, Rayon))

# 3: the thirteen-year-old had to climb past one girl to visit the twelve-year-old
s.add(climbs_past_n(Thirteen, Twelve, 1))

# 4: the girl who slept in rayon was next to the girl who slept in polyester
s.add(next_to(Rayon, Polyester))

# 5: the girl who was a whiz at math was next to the girl who wore braids
s.add(next_to(Mathematics, Braids))

# 6: Taddy had to climb past one girl to visit the eleven-year-old
s.add(climbs_past_n(Taddy, Eleven, 1))

# 7: the girl who ran like greased wind had to climb past one girl to visit the girl who had an astounding memory
s.add(climbs_past_n(Running, Memory, 1))

# 8: the girl who won every dance competition she ever entered climbed past two girls to visit the eleven-year-old
s.add(climbs_past_n(Dancing, Eleven, 2))

# 9: the girl who wore braids was next to Elsay
s.add(next_to(Braids, Elsay))

# 10: the math genius climbed past three of her sisters to visit the girl who slept in voile pajamas
s.add(climbs_past_n(Mathematics, Voile, 3))

# 11: Elsay climbed past one girl to visit the math genius
s.add(climbs_past_n(Elsay, Mathematics, 1))

# 12: the eleven-year-old climbed past two sisters to visit the girl who wore her hair in a bob
s.add(climbs_past_n(Eleven, Bob, 2))

# 13: the nine-year-old climbed past two girls to visit the magician
s.add(climbs_past_n(Nine, Magic, 2))

# 14: the girl who wore a chignon would climb past one sister to visit the girl who slept in cotton pajamas
s.add(climbs_past_n(Chignon, Cotton, 1))

# 15: the girl who wore a chignon was next to the magician
s.add(next_to(Chignon, Magic))

# 16: Gillian climbed past one girl to visit the girl whose gift was dancing
s.add(climbs_past_n(Gillian, Dancing, 1))

# 17: the girl who wore an updo had to climb past two of her sisters to visit the girl who slept in rayon pajamas
s.add(climbs_past_n(Updo, Rayon, 2))

# 18: the fourteen-year-old climbed past one girl to visit the girl who wore a bob
s.add(climbs_past_n(Fourteen, Bob, 1))

# 19: the girl who slept in cotton had to climb past one sister to visit the math whiz
s.add(climbs_past_n(Cotton, Mathematics, 1))

# 20: the twelve-year-old climbed past two girls to visit the girl who wore a chignon
s.add(climbs_past_n(Twelve, Chignon, 2))

# 21: Taddy climbed past one girl to visit the girl who slept in sateen pajamas
s.add(climbs_past_n(Taddy, Sateen, 1))

# 22: the nine-year-old was next to the girl who slept in linen pajamas
s.add(next_to(Nine, Linen))

# 23: the girl with the prodigious memory was next to Gillian
s.add(next_to(Memory, Gillian))

# 24: the thirteen-year-old had to climb past one girl to visit the girl who slept in linen
s.add(climbs_past_n(Thirteen, Linen, 1))

# 25: the eleven-year-old climbed past three of her sisters to visit the girl who could perform astonishing magic tricks
s.add(climbs_past_n(Eleven, Magic, 3))

# 26: the girl with the tremendous memory was next to the ten-year-old
s.add(next_to(Memory, Ten))

# 27: Anda had to climb past three girls to visit Leora
s.add(climbs_past_n(Anda, Leora, 3))

# 28: the girl who was a master magician climbed past two sisters to visit the girl who wore a ponytail
s.add(climbs_past_n(Magic, Ponytail, 2))

# Solve and print ALL solutions
if False:
    solution_count = 0
    while s.check() == sat:
        solution_count += 1
        m = s.model()
        print(f"Solution {solution_count}:\n")

        # Create reverse mapping: bunk -> attributes
        result = {i: {} for i in range(1, 7)}

        for name in ['Anda', 'Elsay', 'Gillian', 'Leora', 'Mildred', 'Taddy']:
            bunk = m.eval(eval(name)).as_long()
            result[bunk]['name'] = name

        for age in ['Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen']:
            bunk = m.eval(eval(age)).as_long()
            result[bunk]['age'] = age

        for h in ['Braids', 'Bob', 'Chignon', 'Mullet', 'Ponytail', 'Updo']:
            bunk = m.eval(eval(h)).as_long()
            result[bunk]['hair'] = h

        for p in ['Cotton', 'Linen', 'Polyester', 'Rayon', 'Sateen', 'Voile']:
            bunk = m.eval(eval(p)).as_long()
            result[bunk]['pajamas'] = p

        for t in ['Dancing', 'Magic', 'Mathematics', 'Memory', 'Running', 'Singing']:
            bunk = m.eval(eval(t)).as_long()
            result[bunk]['talent'] = t

        print(f"{'Bunk':<6} {'Name':<10} {'Age':<12} {'Hair':<10} {'Pajamas':<12} {'Talent':<12}")
        print("-" * 70)
        for bunk in range(6, 0, -1):  # Top to bottom
            r = result[bunk]
            print(f"{bunk:<6} {r['name']:<10} {r['age']:<12} {r['hair']:<10} {r['pajamas']:<12} {r['talent']:<12}")
        print()

        # Block current solution
        block = []
        for v in names + ages + hair + pajamas + talents:
            block.append(v != m.eval(v))
        s.add(Or(block))

# Six of the computers, as the puzzlers were soon to discover, were labelled, from left to right, "Top Bunk", "Second From Top Bunk", "Third From Top Bunk", "Third From Bottom Bunk", "Second From Bottom Bunk", and "Bottom Bunk"; each of their screens had the following five blanks: "Name: ______", "Age: ______", "Hairstyle: ______", "Pajama: ______", and "Talent: ______", which, as the puzzlers would soon find by pressing various keys, could be filled respectively with "Anda", "Elsay", "Gillian", "Leora", "Mildred", or "Taddy"; "Nine", "Ten", "Eleven", "Twelve", "Thirteen", or "Fourteen"; "Braids", "Bob", "Chignon", "Mullet", "Ponytail", or "Updo"; "Cotton", "Linen", "Polyester", "Rayon", "Sateen", or "Voile"; and "Dancing", "Magic", "Mathematics", "Memory", "Running", or "Singing".

# The rest of the story has been enciphered by adding to the original plaintext the thirty answers to the puzzle, in order from left to right (or top bunk down), in title case and concatenated without intervening commas or spaces.

# So, for example, one possible, correctly formatted solution, would be: "AndaNineBraidsCottonDancingElsayTenBobLinenMagicGillianElevenChignonPolyesterMathematicsLeoraTwelveMulletRayonMemoryMildredThirteenPonytailSateenRunningTaddyFourteenUpdoVoileSinging"

solution = "MildredFourteenChignonVoileSingingLeoraThirteenUpdoSateenMagicElsayTenBobCottonDancingTaddyTwelveBraidsLinenMemoryGillianNinePonytailRayonMathematicsAndaElevenMulletPolyesterRunning"

# 1      Mildred    Fourteen     Chignon    Voile        Singing
# 2      Leora      Thirteen     Updo       Sateen       Magic
# 3      Elsay      Ten          Bob        Cotton       Dancing
# 4      Taddy      Twelve       Braids     Linen        Memory
# 5      Gillian    Nine         Ponytail   Rayon        Mathematics
# 6      Anda       Eleven       Mullet     Polyester    Running
D68 = add89(advance(D67), solution, False)
#print(D68,end='')

# 69
I = """
Thirteen Ways of Looking At The Same Five People

1.
Five friends, Cath, Ed, Kate, Lore, and Paul,
    Hold different things, are different ages,
Wear different hats upon their heads; and all
    Prefer to read from different poets' pages.

2.
One likes above all poets Blake; one's twelve years old;
One's name is Cath; one holds a ski; one's hat is gold.

3.
One's favorite poet's Plath; another holds a kite;
One's name is Ed; one's sixty-four; one's hat is white.

4.
One's name is Kate; one's hat is red; one's twenty-one;
One holds an awl; another's best-loved poet's Donne.

5.
One has the name of Paul; one's favorite poet's Stein;
One's fifty-three; one's hat is blue; one holds a sign.

6.
One holds a rake; one's thirty-eight; one's hat is taupe;
Another's name is Lore; another likes best Pope.

7.
Two of the friends
    Collect odd odds and ends:
The one is Lore;
    The other's sixty-four.

8.
One's twenty-one; another nothing reads but Plath;
One's hat is taupe; one holds a sign; one's name is Cath.

9.
One's name is Lore; one's hat is white; one's fifty-three;
One's favorite poet's Donne; another holds a ski.

10.
One's sixty-four; one's hat is gold; one's name is Paul;
Another reads but Pope; another holds an awl.

11.
One's favorite poet's Blake; another's name is Kate;
One holds a kite; one's hat is blue; one's thirty-eight.

12.
One's age is twelve; one holds a rake; one's hat is red;
Another favors Stein; another's name is Ed.

13.
Two of the five
    Can't swim, don't float, won't dive:
The one loves Blake;
    The other holds a rake.
"""

N = ['Cath', 'Ed', 'Kate', 'Lore', 'Paul']
h, a, t, p = [{n: z3.Int(f'{c}_{n}') for n in N} for c in 'hatp']
s = z3.Solver()

for d in [h, a, t, p]:
    s.add(z3.Distinct(*d.values()), *[z3.And(d[n] >= 0, d[n] <= 4) for n in N])

c = [0]
def stanza(items):
    inds = []
    for x in items:
        if isinstance(x, str): inds.append(N.index(x))
        else:
            d, v = x; c[0] += 1; i = z3.Int(f'i{c[0]}')
            s.add(i >= 0, i <= 4, *[(d[n] == v) == (i == j) for j, n in enumerate(N)])
            inds.append(i)
    s.add(z3.Distinct(inds))

stanza([(p,0), (a,0), 'Cath', (h,4), (t,1)])  # 2: Blake;12;Cath;ski;gold
stanza([(p,2), (h,1), 'Ed', (a,4), (t,4)])    # 3: Plath;kite;Ed;64;white
stanza(['Kate', (t,2), (a,1), (h,0), (p,1)]) # 4: Kate;red;21;awl;Donne
stanza(['Paul', (p,4), (a,3), (t,0), (h,3)]) # 5: Paul;Stein;53;blue;sign
stanza([(h,2), (a,2), (t,3), 'Lore', (p,3)]) # 6: rake;38;taupe;Lore;Pope
s.add(a['Lore'] != 4)                         # 7: Lore≠64 (two collectors)
stanza([(a,1), (p,2), (t,3), (h,3), 'Cath']) # 8: 21;Plath;taupe;sign;Cath
stanza(['Lore', (t,4), (a,3), (p,1), (h,4)]) # 9: Lore;white;53;Donne;ski
stanza([(a,4), (t,1), 'Paul', (p,3), (h,0)]) # 10: 64;gold;Paul;Pope;awl
stanza([(p,0), 'Kate', (h,1), (t,0), (a,2)]) # 11: Blake;Kate;kite;blue;38
stanza([(a,0), (h,2), (t,2), (p,4), 'Ed'])   # 12: 12;rake;red;Stein;Ed
for n in N: s.add(z3.Implies(p[n] == 0, h[n] != 2)) # 13: Blake≠rake

if s.check() == z3.sat:
    m = s.model()
    H, A, T, P = ['awl','kite','rake','sign','ski'], [12,21,38,53,64], ['blue','gold','red','taupe','white'], ['Blake','Donne','Plath','Pope','Stein']
    #for n in N: print(f"{n}: {H[m[h[n]].as_long()]}, {A[m[a[n]].as_long()]}, {T[m[t[n]].as_long()]}, {P[m[p[n]].as_long()]}")

# Cath: rake, 64, blue, Donne
# Ed: awl, 53, taupe, Blake
# Kate: sign, 12, white, Pope
# Lore: kite, 21, gold, Stein
# Paul: ski, 38, red, Plath

# There were five computers labelled, from left to right, "Cath", "Ed", "Kate", "Lore", and "Paul", whose screens each had four blanks: "Holds: ______", "Age: ______", "Hat: ______", and "Poet: ______".
# The rest of the story has been enciphered by adding to the original plaintext the twenty answers to the puzzle in order, in title case (e.g., "Twenty-One") and concatenated without intervening commas or spaces.

#solution = 'KiteFifty-ThreeRedPopeSignThirty-EightGoldDonneSkiSixty-FourTaupeSteinAwlTwelveBluePlathRakeTwenty-OneWhiteBlake'
solution = 'RakeSixty-FourBlueDonneAwlFifty-ThreeTaupeBlakeSignTwelveWhitePopeKiteTwenty-OneGoldSteinSkiThirty-EightRedPlath'
D69 = add89(advance(D68), solution, False)
#print(D69,end='')

# 70
eq(fromButterfly('Orange yellow quartz lavender emerald, lavender yellow quartz orange.'), 'sound nous.')
eq(fromButterfly('Said the butterflies at last, Silver yellow plum gold, jet plum gold kiwi gold plum orange, lavender yellow lavender gold, yellow kiwi, jet gold lavender lavender gold plum, yellow kiwi, silver yellow lavender emerald yellow lavender, jet silver quartz orange, lavender quartz plum orange gold orange, orange yellow lavender turquoise, jet silver quartz orange, orange yellow, yellow lavender.'), '[Said][the][butterflies][at][last] lore prefers none of penner of london plus nurses song plus so on.')

solution = 'hellofludderbee'
D70 = add89(advance(D69), solution, False)
# print(D70,end='')

# 71
I = """
00 01 02 03 04 05 06 07;
00 01 02 07 04 05 06 03.
08 09 glided through 08 sky;
08 latter 0A 02 0B hat.

0C 0D, 02 0B, 05 06 0E.
One time he 0A his welcome out:
They 0E him 0E 0C couch 06 straw,
And "09 0D!" were heard 06 shout.
""".strip()
OPTS = ["a", "bat", "cricket", "fly", "former", "friend", "loved", "saw", "the", "their", "there", "to", "was", "who", "wore"]
REPLACE = {
    '08': 'the', 
    '06': 'to',
    '0A': 'wore',
    '09': 'former',
    '0E': 'saw',
    '02': 'a',
    '0B': 'cricket',
    '03': 'bat',
    '0C': 'their',
    '0D': 'friend',
    '05': 'loved',
    '04': 'who',
    '00': 'there',
    '01': 'was',
    '07': 'fly',
}
for line in I.splitlines():
    for k,v in REPLACE.items():
        line = line.replace(f'{k}', f'{v}')
    #print(line)


# The rest of the story has been enciphered by adding to its original plaintext the completed poem, including line breaks and all appropriate capitalization -- i.e., the words filling in the blanks should NOT be in uppercase (as they appear on the panels) but in regular lowercase, unless requiring capitalization. (Don't forget that names, the first word of lines of poetry, and the first word of quoted speech are usually capitalized!)

solution = '''
There was a bat who loved to fly;
There was a fly who loved to bat.
The former glided through the sky;
The latter wore a cricket hat.

Their friend, a cricket, loved to saw.
One time he wore his welcome out:
They saw him saw their couch to straw,
And "Former friend!" were heard to shout.
'''.strip()

D71 = add89(advance(D70), solution, False)
# print(D71,end='')

# 72
I = """
00 01 shoe does on 02 foot 03 belong;
I 01 04 05, which wasn't 02, 06 wrong.

She, truant 07 08 law 09, sees 08 0A.
0B 0A 06 09 director 0C 0B 05.

0D finds it 0E 0F dig his mother's 0G;
He'd, if 0D could, 0H 0G, 0E woman 0I.

0J 0K of summer 03 be called 00 0L.
0J sit by 0L, eat straight 07 0K. Oh, 0M.

0N 0O, 0P-lighted, 0Q-shaped 0R 0S 0Q;
Till round-end 0R, 0S 0O each other's clocks.

Our aunts, 0T 0U, 0V 0W 0X gift.
"00 0X 0U 0Y 0V," think we, miffed.

0I those 0Y few 0T set them, none should have 0F take 0W turn
0F 0M 08 0P and douse 08 0C 0H 0N 08 04 still burn.
""".strip()
OPTS = ["a", "bad", "box", "but", "can", "clean", "darn", "fair", "fan", "fires", "firm", "from", "grave", "hard", "he", "her", "in", "left", "man", "mine", "not", "present", "pretty", "right", "rings", "save", "that", "the", "their", "there", "they", "to", "well", "who", "you"]

BY_LEN = defaultdict(list)
for w in OPTS:
    BY_LEN[len(w)].append(w)

"""
a left shoe does on right foot not belong;
I left mine there, which wasn't right, but wrong.

She, truant from the law firm, sees the fair.
her fair but firm director fires her there.

he finds it hard to dig his mother's grave;
He'd, if he could, that grave, hard woman save.

you can of summer not be called a fan.
you sit by fan, eat straight from can. Oh, man.

in clean, well-lighted, 0Q-shaped 0R 0S 0Q;
Till round-end 0R, 0S clean each other's clocks.

Our aunts, who darn, present their pretty gift.
"a pretty darn bad present," think we, miffed.

save those bad few who set them, none should have to take their turn
to man the well and douse the fires that in the mine still burn.
"""
OPTS = ['rings', 'they']

REPLACE = {
    '07': 'from',
    '08': 'the',
    '0D': 'he',
    '0G': 'grave',
    '0P': 'well',
    '0F': 'to',
    '0E': 'hard',
    '03': 'not',
    '0W': 'their',
    '09': 'firm',
    '0I': 'save',
    '0H': 'that',
    '0C': 'fires',
    '0T': 'who',
    '0N': 'in',
    '04': 'mine',
    '02': 'right',
    '00': 'a',
    '01': 'left',
    '06': 'but',
    '05': 'there',
    '0A': 'fair',
    '0B': 'her',
    '0M': 'man',
    '0V': 'present',
    '0U': 'darn',
    '0X': 'pretty',
    '0Y': 'bad',
    '0L': 'fan',
    '0J': 'you',
    '0K': 'can',
    '0O': 'clean',
    '0S': 'they',
    '0R': 'rings',
    '0Q': 'box',
}
#print(sorted(set(OPTS) - set(REPLACE.values())))

for k,v in REPLACE.items():
    assert k in I, f'{k=}'
    I = I.replace(f'{k}', f'{v}')
#print(I)

#for k,v in BY_LEN.items():
#    print(k, v)
# 1 ['a']
# 2 ['he', 'in', 'to']
# 3 ['bad', 'box', 'but', 'can', 'fan', 'her', 'man', 'not', 'the', 'who', 'you']
# 4 ['darn', 'fair', 'firm', 'from', 'hard', 'left', 'mine', 'save', 'that', 'they', 'well']
# 5 ['clean', 'fires', 'grave', 'right', 'rings', 'their', 'there']
# 6 ['pretty']
# 7 ['present']

# The rest of the story has been enciphered by adding to its original plaintext the completed poem.
solution = """A left shoe does on right foot not belong;
I left mine there, which wasn't right, but wrong.

She, truant from the law firm, sees the fair.
Her fair but firm director fires her there.

He finds it hard to dig his mother's grave;
He'd, if he could, that grave, hard woman save.

You can of summer not be called a fan.
You sit by fan, eat straight from can. Oh, man.

In clean, well-lighted, box-shaped rings they box;
Till round-end rings, they clean each other's clocks.

Our aunts, who darn, present their pretty gift.
"A pretty darn bad present," think we, miffed.

Save those bad few who set them, none should have to take their turn
To man the well and douse the fires that in the mine still burn."""

D72 = add89(advance(D71), solution, False)
#print(D72,end='')

assert D72 == open('72').read()

# 73
def doCapitalize(S):
    NEW_S = []
    in_quote = False
    should_capitalize = True
    for i,c in enumerate(S):
        if should_capitalize and c.isalpha():
            NEW_S.append(c.upper())
            should_capitalize = False
        else:
            NEW_S.append(c)
        if c in '".\n':
            if c=='"':
                if in_quote:
                    in_quote = False
                else:
                    should_capitalize = True
                    in_quote = True
            else:
                if c=='.' and S[i-1]=='.' and S[i-2]=='.':
                    should_capitalize = False
                else:
                    should_capitalize = True
    return ''.join(NEW_S)

def findFix(have, want, currentSolution) -> str:
    ans = []
    for i in range(len(have)):
        hi = have[i]
        wi = want[i]
        ci = currentSolution[i]

        distance = ALPHABET.index(wi)-ALPHABET.index(hi)
        ni = ALPHABET[(ALPHABET.index(ci)-distance+len(ALPHABET))%len(ALPHABET)]
        ans.append(ni)
    return ''.join(ans)

START = """
00 01 02 place 03 04 certain 05 06 07 08, 09 07 0A 0B 0C 0D 0E 0F 0G 0H 0I 03 07 0J.

04 0K 0D 04 0L decide 0M 0N 04 0O 0P.

07 0K drives; 0Q 0R 0M toot 07 0S.

0T 0U 06 07 0V 0W.

"0X 0Y 0Z 10?" 07 0L 11.

"12 13 0Y 0X," 14 07 0K.

07 15, 16, stingy 0L 14, "17 18 19 1A." 1B 14, "17 1C 1D 0Z 04 1E 1F."

"1G 1H 1I 1J," 14 07 0K. "1K 03 1L."

0T 1M 07 1N 0H 12 07 1O 13.

"1P 1Q 0B 1R?" 11 07 0L, 1S 0R 1O 04 1T, 1U 1V 04 0W.

"1K 1W 1X."

"1Y 1Z 0B 1V 20," 07 0L 21.

"07 22 0B 0E," 07 0K 23. "17 18 0M 24 1R."

0T 0N 07 25, 26 07 casino.

"27 19 28," 14 07 0L.

0T 29 07 2A. 07 0K, 1S 2B 1D, 2C 2D: 0Q 2C 2E 2F 07 0L, 1S 2G 2H. "1P 04 2I-2J!" 1B 14, 2K 2L 2M.

2N, 06 07 2O, 2P 04 0S band 1M 2Q 2R 2S 0D 29 0A, 07 0K 2T 04 2U, 07 0L 04 2V 12 2W. 0T 2X.

"00 0B 2E 2F 04 0W 12 2Y," 14 07 0K.

07 0L 2Z 30 31 06 32 2W. "17 0Z 0M 33 07 34," 1B 14.

09 1B 35, 1B notices 04 36 37 07 next 38.

"1P 0B 1Y 39?" 11 07 0L. "0G 3A 1E?"

"2K," 14 07 36.

"2I 1L 3B 3A 04 2X. 1P 1H 3A 0Z?"

"2D ... 1J. 04 3C Mary."

(07 0K 02 2H 3D 1A.)

04 0V 2R 1F 35 0M 3E 32 05 flirting 3F 07 0L. "3A 2E 1N 3G, 0L."

"3H 0S," 14 07 0L.

"3I 0G 3J," 14 07 1F. "3K."

"1I 3H, 3L," 14 07 36.

"3M 2Q 3N 39," 14 07 0L.

"3M 2Q 3N 3O," 14 07 1F.

"3P 3A 3E 30 0C 1T 2C 0M 3Q?"

"3A 2E 3R 3S 17 1C 3Q 3A," 14 07 1F.

"1C 1I 15, 3L," 14 07 36.

07 1F -- 2L 1B 3P 0K 0M 27 2T -- 14, "3H 3T."

"1P 0B 1G supposed 0M 15?" 14 07 0L. "3I 0G 3U, 3A 3K."

07 1F, 3V, brandishes 32 3J 0D prepares 0M 24.

07 36, 04 3W, 0F.

07 1F 3X 04 38 06 3R. 07 0L 3Y 3Z 04 2W 06 07 40; 07 0K 3Y 3Z 04 33 06 07 3O.

07 1F 41 42 04 2V.

"1Z 2H!" 14 07 0L.

07 1F 3U 07 2V; 07 0K 0B able 0M 0L 1W 06 1Q. "3M 16!"

07 0L 3T 2M 3F 04 2U 0P; 07 0K, despite 3D 10, 41 42 04 28 2O.

0T 25 07 1F 3F 2Z. 0M 3B 3G, 1B 2Y 2H 12 04 43.

07 43 2B; 2V shatters; everyone 21 3Z 08, 1X 01, 2J 0M 07 0J, 2P 32 34 2G 04 2S.

3C 31 2D 2H 12 04 0I 20.

07 0K 0D 0L 44 into 07 0U, 0D 26, fearing 04 24 12 assault 0D 22, 44 07 0O.

2N, 07 0L, 3V, 23 07 1Q 09 1G 1F 36 2H 12 07 43.

1U 07 0K, 37 40 04 3W, 14, "17 3S 1B didn't 2A."

Meanwhile, far 3G, 3X 29 2J 07 3O 12 07 36.
""".strip()
START_OPTS = ["a", "air", "an", "and", "antlers", "are", "arms", "asks", "at", "away", "back", "bar", "Barry", "battery", "be", "bear", "better", "big", "Bloody", "blows", "bottom", "breaks", "bubbles", "buck", "buffet", "but", "can't", "charge", "close", "club", "country", "course", "date", "dead", "deep", "die", "dives", "do", "does", "don't", "dove", "down", "drink", "duck", "dummy", "even", "face", "fall", "find", "flee", "follow", "for", "forgot", "get", "gives", "glass", "golf", "ground", "half", "harass", "have", "he", "head", "her", "him", "himself", "his", "hit", "hope", "horn", "I", "in", "is", "it", "it's", "just", "later", "lead", "leaves", "let", "likes", "little", "lot", "me", "mean", "my", "name", "nice", "nine", "not", "observes", "odd", "of", "okay", "old", "on", "one", "orders", "out", "pacifist", "park", "picks", "play", "punch", "remembers", "reservations", "returns", "rock", "roll", "says", "she", "single", "snorting", "some", "sorry", "story", "stout", "strikes", "sweet", "table", "takes", "tears", "than", "that", "that's", "the", "then", "these", "they", "this", "time", "to", "up", "visit", "wallet", "watch", "we", "well", "what", "when", "where", "who", "will", "window", "wings", "with", "wound", "you", "your"]

REPLACE = {
    '2V': 'glass',
    '07': 'the',
    '3G': 'away',
    '00': 'this',
    '01': 'story',
    '02': 'takes',
    '03': 'on',
    '04': 'a',
    '14': 'says',
    '0D': 'and',
    '0M': 'to',
    '0K': 'bear',
    '0L': 'duck',
    '11': 'asks',
    '0S': 'horn',
    '1B': 'he',
    '12': 'of',
    '0T': 'they',
    '1P': 'what',
    '13': 'course',
    '2U': 'stout',
    '36': 'dove',
    '06': 'in',
    '2T': 'orders',
    '1Q': 'time',
    '1R': 'it',
    '2H': 'out',
    '43': 'window',
    '21': 'observes',
    '38': 'table',
    '0B': 'is',
    '3C': 'Bloody',
    '1Z': 'watch',
    '3F': 'with',
    '3D': 'her',
    '05': 'date',
    '09': 'when',
    '1F': 'buck',
    '35': 'returns',
    '2B': 'breaks',
    '0N': 'visit',
    '15': 'mean',
    '1C': "don't",
    '1G': 'that',
    '1H': 'will',
    '1J': 'okay',
    '08': 'fall',
    '1E': 'single',
    '1W': 'just',
    '1Y': 'your',
    #'20': 'nice',
    '2Y': 'dives',
    '0G': 'are',
    '0P': 'club',
    '22': 'battery',
    '3B': 'get',
    '24': 'charge',
    '0E': 'dead',
    '0Q': 'she',
    '0R': 'likes',
    '0U': 'park',
    '2I': 'let',
    '2J': 'down',
    '29': 'roll',
    '3W': 'pacifist',
    '0F': 'leaves',
    '3J': 'antlers',
    '3I': 'these',
    '3K': 'dummy',
    '2X': 'drink',
    '2N': 'later',
    '32': 'his',
    '23': 'remembers',
    '3V': 'snorting',
    '3O': 'face',
    '3Y': 'gives',
    #'3Z': 'up',
    '2A': 'die',
    '0A': 'air',
    '0C': 'sweet',
    '0H': 'nine',
    '0I': 'deep',
    '0J': 'ground',
    '0O': 'country',
    '1O': 'golf',
    '3E': 'find',
    '1L': 'me',
    '0V': 'big',
    '0W': 'lot',
    '1S': 'who',
    '44': 'flee',
    '26': 'then',
    '1T': 'little',
    '1U': 'but',
    '25': 'buffet',
    '0Y': 'we',
    '0X': 'do',
    '0Z': 'have',
    '10': 'reservations',
    '1K': "it's",
    '3A': 'you',
    '2G': 'strikes',
    '16': 'close',
    '17': 'I',
    '18': 'forgot',
    '19': 'my',
    '1A': 'wallet',
    '1D': 'even',
    '1I': 'be',
    '1M': 'play',
    '1N': 'back',
    '1X': 'one',
    '1V': 'not',
    '20': 'wound',
    '27': 'follow',
    '28': 'lead',
    '2C': 'does',
    '2D': 'well',
    '2E': 'better',
    '2F': 'than',
    '2O': 'bar',
    '2R': 'old',
    '3H': 'nice',
    '3L': 'Barry',
    '3S': 'hope',
    '3P': "can't",
    '30': 'some',
    '3Q': 'harass',
    '33': 'hit',
    '34': 'head',
    '3Z': 'him',
    '2Z': 'blows',
    '31': 'bubbles',
    '2S': 'rock',
    '3M': "that's",
    '2Q': 'an',
    '2P': 'where',
    '3N': 'odd',
    '39': 'name',
    '2M': 'himself',
    '3T': 'arms',
    '3U': 'wings',
    '41': 'picks',
    '42': 'up',
    '2W': 'punch',
    '2K': 'sorry',
    '2L': 'for',
    '37': 'at',
    '40': 'bottom',
    '3R': 'half',
    '3X': 'tears',
}

SEEN = set()
for k,v in REPLACE.items():
    assert k not in SEEN, f'{k=}'
    assert v not in SEEN, f'{v=}'
    SEEN.add(k)
    SEEN.add(v)
    assert k in START, f'{k=}'
    assert v in START_OPTS, f'{v=}'
    START = START.replace(f'{k}', f'{v}')

START = doCapitalize(START)

#print(sorted(set(START_OPTS) - set(REPLACE.values())))
#print(START)
#print(sorted(set(START_OPTS) - set(REPLACE.values())))
#print(len(sorted(set(START_OPTS) - set(REPLACE.values()))))

solution = START

D73 = add89(advance(D72), solution, False)
#print(D73,end='')
#print(D73[:2000],end='')
#print()
#TEXT = D73[:2000]
#for i,(c1,c2) in enumerate(zip(solution, TEXT)):
#    print(i,repr(c1),repr(c2))

# 74
I = """
"One lies," said Frank of Bea and Quinn.
"Both lie," said Frank of Tom and Phinn.

"He lies," said Wes of Vic, who said
"Ut lies," who said the same of Ned.

"Just one of Seth, Quinn, Em, and Bea
Are honest," Frank said earnestly.

"Of five: me, Oz, Raine, Chad, and Lou,"
Said Mar, "there are an honest two."

Phinn, Xu, and Bea drawn from the crowd,
"Just one is honest," Frank avowed.

"Among myself, Chad, Lou, and Mar,"
Said Oz, "three honest persons are."

Said Frank of Xu, Phinn, Tom, and Kay,
"All four are honest as the day."

"He lies," said Geoff of Hank, who said
"Irv lies," who said the same of Ned.

"One lies," said Frank of Phinn and Tom.
"Of Zach and Jai, one lies," said Dom.

"Me 'n Mar's both honest," Chad averred.
Said Raine, "Chad's honest." Lou concurred.

Asked who of Bea, Quinn, Phinn, Tom, Em
Were honest, Frank said, "All of them."

"Of my two comrades, Dom and Jai,"
Attested Zach, "Both never lie."

Frank talked about Phinn, Em, and Bea:
"Just one's a liar of the three."

"Geoff lies," said Ann. "Yves lies," said Wes.
Both Vic and Geoff lie? Yves said, "Yes."
"""
# 0=lie, 1=true

# DONE

# CONCLUSION
# F=0. P=1. T=1.
# W=1. U=1. I=1. G=1. V=0. N=0. H=0. Y=0. A=0.
# Z=0. D=0. J=0.
# M=0. C=0. R=0. L=0. O=0.

# B+Q != 1
# X+K<=1
# X+B>=1
# B+Q+E<=2
# E+B >= 1
# S+Q+E+B >=2

#"One lies," said Frank of Bea and Quinn.
#"Both lie," said Frank of Tom and Phinn.
#"Just one of Seth, Quinn, Em, and Bea Are honest," Frank said earnestly.
# Phinn, Xu, and Bea drawn from the crowd, "Just one is honest," Frank avowed.
# Said Frank of Xu, Phinn, Tom, and Kay, "All four are honest as the day."
# "One lies," said Frank of Phinn and Tom.
# Asked who of Bea, Quinn, Phinn, Tom, Em Were honest, Frank said, "All of them."
# Frank talked about Phinn, Em, and Bea: "Just one's a liar of the three."

# P=1. T=1.
# B+Q in [0,2]
# E+B in [0,2]
# S+Q+E+B != 1
# X+B >= 1
# X+K <= 1
# B+Q+E <= 2

#E=Q=B=0. S=0. X=1.

# CLUES
# Y != W != V != U != N != I != H != G != A

solution = ''.join(sorted('ptwuigx'))
D74 = add89(advance(D73), solution, False)
#print(D74,end='')

# 75

I = """
My dearest Hugh ...
It was great to get your latest letter. Thank you.
I find it hard to write today. It's something merely
to do with the weather I'd bet. Although I am by now
a veteran epistolist (do you think that's the word?),
still I find every letter under a period of rain
is difficult to write ... Yes, when the sky is grey
I get a pain in my forehead. But don't worry. I'm
fine. Everything is, actually, fine. I'm well enough.
Cannot seem to write, that's all. Guess I will have to
just put this aside to finish another day. In the
meantime, I will think of you ... and draft a love note
in my mind. Wish you weren't there!
Love, Suzie
""".strip()
G = I.splitlines()
R = len(G)
C = max([len(row) for row in G])
ans = []
for r in range(R):
    for c in range(len(G[r])):
        if G[r][c]=='.':
            ans.append(G[r+1][c])
solution = ''.join(ans)
solution = 'get me the hell out of here'
D75 = add89(advance(D74), solution, False)
# print(D75,end='')

# 76

"""
Some batteries were stolen from a room
Wherein nine robots overnight were left.
This question answer by deduction: Whom
Among the nine do you suspect of theft?

"Midst Sue, Ben, Tate, Zo, Jen, and Lief, five sobots
Stand," Viv declared. "Among Jen, Tate, Sue, Ben
Viv, Mo, and Lief, there are two guilty robots,"
Said Drew. Said Lief, "Of Sue, Tate, Ben, Drew, Jen,

And Viv, there are four innocents." "These all
Are fauxbots," stated Sue: "Zo, Tate, Ben, Drew,
Viv, Mo, and Lief." "Three of those eight had gall
Enough to steal," said Drew. Said Tate, "Of Sue,

Zo, Ben, Drew, Jen, and Mo, one lies." "No thief,"
Swore Viv of Mo. Said Zo, "Just one of four --
Sue, Ben, Mo, Lief -- is guilty." Added Lief,
"I count three liars midst those eight, no more."

"Not one of Sue, Drew, Jen, and Mo's a fauxbot,"
Attested Ben. "None of those other eight
Speak lies," said Sue. Said Mo of Ben, "A sobot."
Said Zo, "Of Sue, Mo, Drew, Jen, Lief, and Tate,

Full five speak truth." "There is, of Sue, Jen, Zo,
And Viv, just one who stole," asserted Mo.
"""
NAMES = ['B', 'D', 'J', 'L', 'M', 'S', 'T', 'V', 'Z']
# S=liar. B=liar. T=liar. M=liar. V=liar. L=liar. Z=liar. D=true!

# M=guilty. Z=guilty. S=guilty.

# GUILTY CLUES
# L -> two_guilty(S,T,B,D,J,V)
# Z -> one_guilty(S,B,M,L)
# M -> one_guilty(S,J,Z,V)


# CLUES

# S -> all_true(8_others)
# S -> all_lie(Z,T,B,D,V,M,L)

# V -> five_true(S,B,T,Z,J,L)
# V -> no_guilty(M)

# D -> two_guilty  (B,J,L,M,S,T,V, )
# D -> three_guilty(B,J,L,M,S,T,V,Z)

# L -> two_guilty(S,T,B,D,J,V)
# L -> three_liars(8_others)

# T -> one_lie(S,Z,B,D,J,M)

# Z -> one_guilty(S,B,M,L)
# Z -> five_true(S,M,D,J,L,T)

# B -> all_true(S,D,J,M)

# M -> all_true(B)
# M -> one_guilty(S,J,Z,V)

solution = 'bdjltv'
D76 = add89(advance(D75), solution, False)
# print(D76,end='')

# 77

I = """
A sobot, you are introduced to five
New friends, whose sort you seek to there derive.

You ask of Hal, "How many of you tell
Untruths?" He answers, "_____." You ponder. "Well,

"Of Hal and _____," you ask, "how many say
What's so?" Gal answers, "One." This claim you weigh.

"All four of these my friends," Hal volunteers,
"Speak _____." But no solution yet appears.

You therefore ask, "Is Val a fauxbot?" "Yes,"
Says _____. --And now you know! You need not guess!

You thank them: "That much testimony was
Enough to tell who doesn't and who does

Lie: Al's a _____; Gal's a _____; Hal's
A _____; Sal's a _____; lastly, Val's
A _____. Knowing you, I call you pals!"
""".strip()
NAMES = ['Al', 'Gal', 'Hal', 'Sal', 'Val']
NUMBERS = ["Zero", "One", "Two", "Three", "Four", "Five"]
MATCHES = {}
if False:
    for number in [0,1,2,3,4,5]:
        for n1 in NAMES:
            for b3 in ['lies', 'truths']:
                for n2 in NAMES:
                    for al,gal,hal,sal,val in itertools.product([False,True],repeat=5):
                        # True == tells the truth
                        lookup = {'Al': al, 'Gal': gal, 'Hal': hal, 'Sal': sal, 'Val': val}
                        liars = 5 - sum([al,gal,hal,sal,val])
                        h1 = (liars == number)
                        if h1 != hal:
                            continue
                        g1 = sum([hal, lookup[n1]])
                        if g1 != gal:
                            continue
                        h2 = (sum([al,gal,sal,val])==(0 if b3=='lies' else 4))
                        #print(al,gal,sal,val,sum([al,gal,sal,val]), b3, h2, hal)
                        if h2 != hal:
                            continue
                        if (not val) != lookup[n2]:
                            continue
                        key = (number,n1,b3,n2)
                        if key not in MATCHES:
                            MATCHES[key] = []
                        MATCHES[key].append((al,gal,hal,sal,val))
                        #print(h1,h1,h2)
    for k,v in MATCHES.items():
        if len(v) == 1:
            number,n1,b3,n2 = k
            al,gal,hal,sal,val = v[0]
            TF = ['fauxbot', 'sobot']
            print(f'{NUMBERS[number]}{n1}{b3}{n2}{TF[al]}{TF[gal]}{TF[hal]}{TF[sal]}{TF[val]}')

solution = 'TwoValtruthsHalfauxbotsobotfauxbotfauxbotsobot'
D77 = add89(advance(D76), solution, False)
# print(D77,end='')

# 78
I = open('78.in').read()
L = [
    # They passed into a bare, cubic room whose damp stone walls and ceiling seemed to secrete their own dim, grey light. In the center of the wall before them was an ordinary wooden door, upon which was hung a sign that read, "Start somewhere; Write this letter capitalized".
    '"Write this letter capitalized"',
    # They entered an identical room with closed doors in the wall before them and in the wall to their right; each sported a sign marked, "Write this letter."
    # "What letter?" said Leland, opening the door to the right (which caused the door they had just passed through to swing softly shut).
    'They took the door to the right marked "Write this letter."',
    # The room it led to had one other door in the opposite wall, marked "Write this letter"; they opened and passed through it
    'They took the door straight ahead marked "Write this letter"',
    # -- then immediately returned, for the room it led to had no other exits.
    'They backtracked',
    # They had no choice but to backtrack again, straight ahead, through the second door they'd passed through, which on this side was marked "Start somewhere; Write this letter capitalized". They passed through it, back to the first room, which Dimity now thought of as the "Start somewhere" room.
    'They backtracked',
    # Their choices were either to backtrack through the very first door, now on their left (which was marked, sure enough, on this side, "How to Write a Poem"), or to continue through the other door marked "Write this letter", now on their right. They went right.
    'They took the door to the right marked "Write this letter"',
    # In this next room, there were doors to the left and straight ahead marked "Write this letter followed by a space." They took the door straight ahead.
    'They took the door straight ahead marked "Write this letter followed by a space."',
    # The only option from the next room was a door to the right marked "Write this letter"; they took it.
    'They took the door to the right marked "Write this letter"',
    # Now there were doors to the left, straight ahead, and to the right, marked "Write this letter". They took the door to the left.
    'They took the door to the left marked "Write this letter"',
    # From the next room, they took the only door, to the left, marked "Write this letter twice".
    'They took the door to the left marked "Write this letter twice"',
    # But the room they entered was a dead end. They backtracked
    'They backtracked',
    #, and (now to the right) backtracked again.
    'They backtracked',
    # Leland pointed to the door on the right marked "Write this letter followed by a space". "That's the one we came through, right?"
    # "Right," said Dimity. "Correct."
    # But she was not as sure as she could wish to be. So she began taking notes.
    # They took the door straight ahead marked "Write this letter".
    'They took the door straight ahead marked "Write this letter"',
    # But the next room was a dead end. They turned around and backtracked.
    'They backtracked',
    # They took the door to the right marked "Write this letter".
    'They took the door to the right marked "Write this letter"',
    # Dead end! They backtracked.
    'They backtracked',
    # Again they backtracked -- taking the door, now straight ahead, that Leland had pointed at, for all the others, they knew, were dead ends.
    'They backtracked',
    # And they backtracked again.
    'They backtracked',
    # They took the door to the right marked "Write this letter followed by a space".
    'They took the door to the right marked "Write this letter followed by a space"',
] + I.split('.')
from collections import deque
actions = deque([])
for line in L:
    line = line.strip()
    IGNORE = {
        'But the next room was a dead end',
        '"This is so stupid," Leland moaned',
        '"I hate this goddamn stupid labyrinth!" cried Leland',
        'Leland groaned, "We\'re just going in circles!"',
        '"I want my mom," Leland grunted',
        '"I\'m tired," murmured Leland',
        '"Dimity, I can\'t go on," said Leland',
        '"Sure you can," said Dimity',
        'Leland clutched his head by the ears and screamed wordlessly',
        '"Let\'s rest awhile," Leland pleaded',
        '"No," said Dimity',
        '"I want to die," mouthed Leland voicelessly',
        '"I really want to die"',
        '"Is this hell?" asked Leland',
        '"This IS hell," said Leland',
        '"We\'re already dead and this is hell"',
        '"Dimity, please!"',
        '',
    }
    # note that backtracking changes direction!
    if 'backtrack' in line:
        action = ('backtrack', None)
        actions.append(action)
    elif line == '"Write this letter capitalized"':
        action = (None, line[1:-1])
        actions.append(action)
    elif line.startswith('They took the door straight ahead marked'):
        move = 'forward'
        write = line.split(' "')[1].removesuffix('"')
        action = (move, write)
        actions.append(action)
    elif line.startswith('They took the door to the right marked'):
        move = 'right'
        write = line.split(' "')[1].removesuffix('"')
        action = (move, write)
        actions.append(action)
    elif line.startswith('They took the door to the left marked'):
        move = 'left'
        write = line.split(' "')[1].removesuffix('"')
        action = (move, write)
        actions.append(action)
    elif line in IGNORE:
        pass
    else:
        assert False, line
    #print(line, action, len(actions))
for action in actions:
    pass
    #print(action)

WALLS = [wall.split() for wall in open('78.walls').read().split('\n\n')]
assert len(WALLS) == 6

def doWrite(ch, write, message):
    if write == 'Write this letter twice followed by a space':
        message.append(ch)
        message.append(ch)
        message.append(' ')
    elif write == 'Write this letter followed by a space':
        message.append(ch)
        message.append(' ')
    elif write == 'Write this letter followed by a semicolon and a space':
        message.append(ch)
        message.append(';')
        message.append(' ')
    elif write == 'Write this letter followed by a period then skip a line':
        message.append(ch)
        message.append('.')
        message.append('\n')
        message.append('\n')
    elif write == 'Write this letter twice with a space in between':
        message.append(ch)
        message.append(' ')
        message.append(ch)
    elif write == 'Write this letter followed by a comma then start a new line':
        message.append(ch)
        message.append(',')
        message.append('\n')
    elif write == 'Write this letter followed by a comma and a space':
        message.append(ch)
        message.append(',')
        message.append(' ')
    elif write == 'Write this letter followed by an exclamation mark':
        message.append(ch)
        message.append('!')
    elif write == 'Write this letter followed by a colon then start a new line':
        message.append(ch)
        message.append(':')
        message.append('\n')
    elif write == 'Write this letter twice':
        message.append(ch)
        message.append(ch)
    elif write == 'Write this letter then start a new line':
        message.append(ch)
        message.append('\n')
    elif write == 'Write this letter twice followed by a comma then skip a line':
        message.append(ch)
        message.append(ch)
        message.append(',')
        message.append('\n')
        message.append('\n')
    elif write == 'Write this letter':
        message.append(ch)
    elif write == 'Write this letter twice followed by a semicolon then start a new line':
        message.append(ch)
        message.append(ch)
        message.append(';')
        message.append('\n')
    elif write == 'Write this letter capitalized':
        message.append(ch.upper())
    else:
        assert False, write

# up right down left
DIR = [(-1,0),(0,1),(1,0),(0,-1)]
R = 30
C = 30
valid_paths = []
r,c,d = 0,0,0
ds = deque([])
path = deque([])
for ai,(move, write) in enumerate(actions):
    #print(f'{r=} {c=} {d=} -- BEFORE {move=} {write=} {ai}/{len(actions)}')
    if move is None:
        pass
    elif move == 'backtrack':
        assert len(ds) > 0
        #print(f'BACKTRACK {d=} {ds[-1]=}')
        d = ds.pop()
        d = (d+2)%4
        r,c = r+DIR[d][0], c+DIR[d][1]
        assert len(path) > 0
        path.pop()
    elif move == 'forward':
        r,c = r+DIR[d][0], c+DIR[d][1]
    elif move == 'left':
        d = (d+3)%4
        r,c = r+DIR[d][0], c+DIR[d][1]
    elif move == 'right':
        d = (d+1)%4
        r,c = r+DIR[d][0], c+DIR[d][1]
    if move in [None, 'forward', 'left', 'right']:
        ds.append(d)
    #print(f'{r=} {c=} {d=} -- AFTER {move=} {write=} {ai}/{len(actions)}')
    if write is not None:
        path.append((r,c, write))
    #print(f'{gi=} {sr=} {sc=}')
    #print(f'{gi=} {sr=}{ sc=}\n{''.join(message)}')
r0 = min(r for (r,c,write) in path)
r1 = max(r for (r,c,write) in path)
c0 = min(c for (r,c,write) in path)
c1 = max(c for (r,c,write) in path)
eq(len(path), 317)
assert (r0,r1,c0,c1) == (-29, 0, -46, 6)

# WALLS[0]=LEFT, WALLS[1]=AHEAD.
G = [r1+r2 for r1,r2 in zip(WALLS[0], WALLS[1])]
R = len(G)
C = len(G[0])
# So we are starting at the bottom row of "ahead" and following the path, and when we go out-of-bounds to the left
# that takes us to the left wall.
sr,sc = 29, 47

message = []
bad = False
for (dr,dc,write) in path:
    r = sr+dr
    c = sc+dc
    if 0<=r<R and 0<=c<C:
        doWrite(G[r][c], write, message)
    else:
        bad = True
assert not bad
eq(''.join(message), '''
Who follows the footsteps of flibbertigibbets
Remarkable gumption and wisdom exhibits.

Three clues are here hidden but easily found:
Repeat the same walk on the opposite wall;
Turn left and, nine letters less far from the ground,
Allowing your head to one side first to fall,

Repeat; and the final clue anyone sees
Who bloodfloods their brainbox and looks twixt their knees,
Beginning wherever, or nearly, they please!
'''.strip())

# 0=left
# 1=ahead
# 2=right
# 3=behind
# 4=floor
# 5=ceiling

# opposite wall = behind?
# walls[2] = right
# walls[3] = behind
G = [r1+r2 for r1,r2 in zip(WALLS[2], WALLS[3])]
#G = list(reversed([list(reversed(row)) for row in G]))
#G = [list(reversed(row)) for row in G]

for sr in range(R):
    for sc in range(C):
        message = []
        bad = False
        for (dr,dc,write) in path:
            r = sr+dr
            c = sc+dc
            if 0<=r<R and 0<=c<C:
                doWrite(G[r][c], write, message)
            else:
                bad = True
        if not bad:
            #print(sr,sc)
            #print(''.join(message))
            pass

solution = 'saydrletmeinimhomethrice'
D78 = add89(advance(D77), solution, False)
#print(D78,end='')

# 79
# Take the rest of the story -- what, did you think you'd escaped? -- and transpose it as a series of ascending rungs, five characters wide.

# miD ,ytif ohw dnuoesrehba flh evowt reirf o,sdneetne t derad ehhs krf tfa.tsri ehT ewbocht sbrd ta depaf rehh ecaon daewop  ot rtesnuh elta :reanerddezilraef  dah  tfelor onof mouqs rsimaessenhehS .tnoc deunic ot  bmilef yba ,let ,dnhguohl on q sselkciu a ,ylttilrom egas elgnigah ,ygnignerom vaeh f ylih morra res ,smaht oreh tdnah uow sne dltnuocna resbo yelcatofeb eh eraeh rdid ddnA .noos dni , ,deek rehlkcunot sedehculiec

#irf ,sdneetne t derad ehhs krf tfa.tsri ehT ewbocht sbrd ta depaf rehh ecaon daewop  ot rtesnuh elta :reanerddezilraef  dah  tfelor onof mouqs rsimaessenhehS .tnoc deunic ot  bmilef yba ,let ,dnhguohl on q sselkciu a ,ylttilrom egas elgnigah ,ygnignerom vaeh f ylih morra res ,smaht oreh tdnah uow sne dltnuocna resbo yelcatofeb eh eraeh rdid ddnA .noos dni , ,deek rehlkcunot sedehculiec

# Dimity, who found herself above
# Dimity, who found herself above her two friends, entered the dark shaft first. The cobwebs that draped at her face had no power to unsettle her: adrenaline had left no fear...
def f79(S):
    S = S[::-1]
    ans = []
    ans.extend(reversed(S[:3]))
    S = S[3:]

    i = 0
    while i+4 < len(S):
        ans.extend(reversed(S[i:i+5]))
        i += 5
    ans = ''.join(ans)
    return ans

D79 = f79(advance(D78))
#print(D79,end='')

# 80
# Transpose the ciphertext that follows onto a grid as a zigzag, three characters high, that moves from left to right.
D80 = advance(D79)
eq(len(D80), 29854)
eq(len(D80)%3, 1)

G = {}
r = 0
dr = 1
c = 0
for ch in D80:
    G[(r,c)] = ch
    #print(f'{r=} {c=}')
    r = r+dr
    if r==2:
        dr = -1
    if r==0:
        dr = 1
    c = c+1
C = c+1

ans = []
for r in range(3):
    for c in range(C):
        if (r,c) in G:
            ans.append(G[(r,c)])
D80 = ''.join(ans)
eq(len(D80), 29854)
#print(D80,end='')

# 81
# Transpose the ciphertext that follows as a series of switchbacks, fifteen characters long, that run alternately up the page and down, progressing overall from left to right.

r = 14
dr = -1
c = 0
D81 = advance(D80)
G = {}
for ch in D81:
    G[(r,c)] = ch
    if r==0 and dr==-1:
        c += 1
        dr = 1
    elif r==14 and dr==1:
        c += 1
        dr = -1
    else:
        r += dr
R = max(r+1 for (r,c) in G)
C = max(c+1 for (r,c) in G)
ans = []
for r in range(R):
    for c in range(C):
        if (r,c) in G:
            ans.append(G[(r,c)])
D81 = ''.join(ans)
# print(D81,end='')

# 82
# Using the ciphertext that follows, build, from the base up, in diagonal layers, a staircase that climbs towards the top-right corner of the page.

#   6
#  53
# 421

# d0 = (0,0)..(0,0)
# d1 = (0,-1)..(-1,0)
# d2 = (0,-2)..(-2,0)
# d3 = (0,-3)..(-3,0)

D82 = advance(D81)
r = 0
c = 0
d = 0
G = {}
for ch in D82:
    G[(r,c)] = ch
    if c==0:
        d += 1
        c = -d
        r = 0
    else:
        r -= 1
        c += 1

ans = []
r0 = min(r for (r,c) in G)
r1 = max(r for (r,c) in G)
c0 = min(c for (r,c) in G)
c1 = max(c for (r,c) in G)
eq((r0,r1,c0,c1,d), (-230, 0, -231, 0, 231))
for r in range(r0,r1+1):
    for c in range(c0,c1+1):
        if (r,c) in G:
            ans.append(G[(r,c)])
D82 = ''.join(ans)
# print(D82,end='')

# 83
# Transpose the ciphertext that follows onto the steps, from bottom to top, of a spiral staircase that rotates counterclockwise in a period of ten steps (the eleventh step is directly above the first); then tip your staircase over to the right and read it like a page in a book, rolling it away from you as necessary to reveal the next line.

def readGrid(G):
    ans = []
    r0 = min(r for (r,c) in G)
    r1 = max(r for (r,c) in G)
    c0 = min(c for (r,c) in G)
    c1 = max(c for (r,c) in G)
    for r in range(r0,r1+1):
        for c in range(c0,c1+1):
            if (r,c) in G:
                ans.append(G[(r,c)])
    return ''.join(ans)


G = {}
r = 0
c = 0
D83 = advance(D82)
for ch in D83:
    G[(r,c)] = ch
    r += 1
    if r==10:
        r = 0
        c += 1
D83 = readGrid(G)
# print(D83,end='')

# 84
# Transpose the following ciphertext onto a tree that grows out of a single character, branching upwards to first left then right; then branching left from each of those new branches (and in order from left to right) before branching right from each (in order from left to right); and so on.

D84 = advance(D83)
N = len(D84)

POS = []
LAYER = [(0,0)]
while len(POS) < len(D84):
    NEW_LAYER = []
    for (r,c) in LAYER:
        POS.append((r,c))
        dc = 2**(15+r)
    for (r,c) in sorted(LAYER):
        dc = 2**(15+r)
        NEW_LAYER.append((r-1, c-dc))
    for (r,c) in sorted(LAYER):
        dc = 2**(15+r)
        NEW_LAYER.append((r-1, c+dc))
    LAYER = NEW_LAYER

G = {}
for p,ch in zip(POS,D84):
    G[p] = ch
D84 = readGrid(G)
assert len(D84) == N
# print(D84,end='')

# 85
# Transpose the following ciphertext onto a counterclockwise centrifugal spiral.

D85 = advance(D84)
OLD = deepcopy(D85)
DIRS = [(-1,0),(0,-1),(1,0),(0,1)]

sd = 1
inc_sz = (1,3)
#for sd in range(4):
#    for inc_sz in [((sd+0)%4, (sd+2)%4), ((sd+1)%4, (sd+3)%4)]:
#        if (sd,inc_sz) != (1,(1,3)):
#            continue
r = 0
c = 0
d = sd
SZ = 1
sz = 1
G = {}
N = len(D85)
for ch in OLD:
    assert (r,c) not in G
    G[(r,c)] = ch
    #if r==0 and c>=0:
    #    print(r,c,ch)
    r,c = r+DIRS[d][0],c+DIRS[d][1]
    sz -= 1
    if sz == 0:
        d = (d+1)%4
        if d in inc_sz:
            SZ += 1
        sz = SZ
D85 = readGrid(G)
assert len(D85) == N
# print(D85,end='')

# 86
# Draw, with the first six characters of the ciphertext that follows, the smallest "S" possible, starting from the upper right and finishing in the lower left; then (using the next characters) draw another such "S" to the left of it, then one below that, and so on, until you have drawn a super-"S" comprising six basic "S"s; then draw a super-super-"S" with six super-"S"s; and so on, recursively, building ever-larger "S"s out of ever-larger "S"s.

D86 = advance(D85)
eq(len(D86), 18279)
def f86(S, *, sr=0, sc=0):
    S_COORDS = [
        # 21
        # 34
        # 65
        (0,0),
        (0,-1),
        (1,-1),
        (1,0),
        (2,0),
        (2,-1),
    ]
    G = {}
    rank = 0
    while 6**(rank+1) < len(S):
        rank += 1
    for i in range(6):
        Spart = S[i*6**rank:(i+1)*(6**rank)]
        if len(Spart)==0:
            continue
        r = sr+S_COORDS[i][0]*6**rank
        c = sc+S_COORDS[i][1]*6**rank
        if rank == 0:
            assert len(Spart) == 1
            assert (r,c) not in G
            G[(r,c)] = Spart[0]
        else:
            Gpart = f86(Spart, sr=r, sc=c)
            for k,v in Gpart.items():
                assert k not in G
                G[k] = v
    return G

G = f86(D86)
D86 = readGrid(G)
# print(D86,end='')

# 87
# Pour out the following ciphertext, character by character, like sand from an hourglass. If the next grain falls upon a grain with space to its left, the new grain will roll left; if there is only space to the right, it will roll that way; otherwise (that is, if the grain it falls upon or rolls onto is surrounded) it will come to rest.

D87 = advance(D86)
G = {}
sr = 0
for ch in D87:
    r = sr
    c = 0
    assert (r,c) not in G
    while True:
        if r==0:
            break
        elif (r-1,c) not in G:
            r -= 1
        elif (r-1,c-1) not in G:
            r -= 1
            c -= 1
        elif (r-1,c+1) not in G:
            r -= 1
            c += 1
        else:
            break
    G[(r,c)] = ch
    sr = max(sr,r+1)
G = {(-r,c): ch for (r,c),ch in G.items()}
D87 = readGrid(G)
print(D87,end='')
