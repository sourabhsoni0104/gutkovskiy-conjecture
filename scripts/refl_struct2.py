from itertools import permutations, combinations
import networkx as nx
from collections import defaultdict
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
    m=len(s); sizes=[len(b) for b in blocks]; out=[]
    for i in range(m):
        off=sum(sizes[j] for j in range(m) if s[j]<s[i])
        out += [off+x for x in blocks[i]]
    return tuple(out)
def G(p):
    g=nx.Graph(); g.add_nodes_from(range(len(p)))
    for i in range(len(p)):
        for j in range(i+1,len(p)):
            if p[i]>p[j]: g.add_edge(i,j)
    return g
def ct(p):
    n=len(p); seen=[0]*n; c=[]
    for s in range(n):
        if not seen[s]:
            k=0; x=s
            while not seen[x]: seen[x]=1; x=p[x]-1; k+=1
            c.append(k)
    return tuple(sorted(c))
blocks=[b for k in (3,4) for b in permutations(range(1,k+1))]
simples=[p for n in (4,5,6) for p in permutations(range(1,n+1)) if is_simple(p) and inC(p)]
for s in simples:
    for i in range(len(s)):
        allowed=[b for b in blocks if inC(inflate(s,[b if j==i else (1,) for j in range(len(s))]))]
        # group by graph iso
        groups=[]
        for b in allowed:
            for gr in groups:
                if nx.is_isomorphic(G(b),G(gr[0])): gr.append(b); break
            else: groups.append([b])
        multi=[gr for gr in groups if len(gr)>1]
        if multi:
            info=[(gr, [ct(inflate(s,[b if j==i else (1,) for j in range(len(s))])) for b in gr]) for gr in multi]
            print(s, 'pos', i+1, info)
