import hashlib
from pathlib import Path

D = open('0').read()

D = D[D.index('eighty-nine puzzles:'):]
D = D[D.index('01:'):]

CHECKSUM = {}
for line in D.splitlines()[:89]:
    id_, hash_ = line.split()
    id_ = id_.removesuffix(':')
    CHECKSUM[int(id_)] = hash_

def sha256(S):
    return hashlib.sha256(S.encode('utf-8')).hexdigest()


E = "To begin with, for example, and to make sure your SHA-256 hash function is working, the hash value or checksum of this sentence, from capital 'T' to concluding colon, expressed in hexadecimal, is:"
assert sha256(E) == '10c0c7d9b0222a5a61601337105f1cbb7b1723b991404b870537095d1174f2b2'

for k,v in CHECKSUM.items():
    k_path = Path(str(k))
    if k_path.exists():
        assert sha256(k_path.read_text()) == v, f'{k=} {v=} {sha256(k_path.read_text())=}'
        print(f'{k=} is correct!')
    else:
        # k not yet solved
        pass
