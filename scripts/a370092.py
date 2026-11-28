from math import comb
from fractions import Fraction
N=700
a=[1]
for n in range(1,N):
    s=Fraction(0)
    for j in range(1,n+1):
        s+= (1-(-1)**j-(-2)**j)*comb(n,j)*a[n-j]
    v=(-1)**n + s/2
    assert v.denominator==1
    a.append(int(v))
import json; json.dump([str(x) for x in a], open('a370092.json','w'))
def eventual_period(seq, start_search=50):
    # minimal p such that seq[n+p]==seq[n] for all n in [n0, len-p) with n0 = start_search
    L=len(seq)
    for p in range(1, (L-start_search)//2):
        if all(seq[n+p]==seq[n] for n in range(start_search, L-p)):
            return p
    return None
for e in range(1,11):
    m=2**e
    s=[x % m for x in a]
    p=eventual_period(s)
    # earliest start of periodicity
    n0=None
    if p:
        for st in range(0,60):
            if all(s[n+p]==s[n] for n in range(st, len(s)-p)): n0=st; break
    print(f'mod 2^{e}: eventual period {p}, phi={m//2}, divides phi: {p is not None and (m//2)%p==0}, periodic from n={n0}')
for m in [3,5,7,9,10,12,15,16,21,25,27,49,100]:
    s=[x % m for x in a]; p=eventual_period(s)
    from sympy import totient
    print(f'mod {m}: period {p}, phi={totient(m)}, divides: {p is not None and totient(m)%p==0}')
