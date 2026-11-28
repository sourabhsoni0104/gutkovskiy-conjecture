from itertools import permutations, combinations
def contains(p, pat):
    k=len(pat)
    for idx in combinations(range(len(p)), k):
        vals=[p[i] for i in idx]
        if all((vals[a]<vals[b])==(pat[a]<pat[b]) for a in range(k) for b in range(a+1,k)):
            return True
    return False
def inC(p): return not contains(p,(3,4,2,1)) and not contains(p,(4,3,1,2))
def is_simple(p):
    n=len(p)
    for i in range(n):
        for j in range(i+1,n):
            if j-i+1 in (1,n): continue
            vals=p[i:j+1]
            if max(vals)-min(vals)==j-i: return False
    return True
def inflate(s, blocks):
    # s permutation of 1..m (tuple), blocks list of tuples
    m=len(s); sizes=[len(b) for b in blocks]
    # value offset for block i: sum of sizes of blocks j with s[j] < s[i]
    out=[]
    for i in range(m):
        off=sum(sizes[j] for j in range(m) if s[j]<s[i])
        out += [off+x for x in blocks[i]]
    return tuple(out)
for n in range(4,9):
    simples=[p for p in permutations(range(1,n+1)) if is_simple(p) and inC(p)]
    print(f'n={n}: simple perms in C: {len(simples)}', simples[:12] if n<=6 else '')
# which blocks can inflate each position of small simples in C
small=[(1,2),(2,1)]
for s in [(2,4,1,3),(3,1,4,2),(2,4,1,5,3),(2,5,3,1,4),(3,1,5,2,4),(4,2,5,1,3),(3,5,1,4,2),(4,1,3,5,2)]:
    if not (is_simple(s) and inC(s)): print(s,'not simple in C'); continue
    allowed={}
    for i in range(len(s)):
        allowed[i]=[b for b in small if inC(inflate(s,[b if j==i else (1,) for j in range(len(s))]))]
    print(s, {i+1:allowed[i] for i in allowed})
