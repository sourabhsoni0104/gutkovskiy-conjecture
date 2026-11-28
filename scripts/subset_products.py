import sys
from sympy import primerange
N = int(sys.argv[1])
# represent products by exponent vectors over primes <= N
ps = list(primerange(2, N+1))
idx = {p:i for i,p in enumerate(ps)}
def vec(m):
    v=[0]*len(ps)
    for p in ps:
        while m%p==0: m//=p; v[idx[p]]+=1
    return tuple(v)
S = {tuple([0]*len(ps))}
for k in range(2, N+1):
    vk = vec(k)
    S |= {tuple(a+b for a,b in zip(s,vk)) for s in S}
    # check conjecture on current S (for n = k)
    bad = None
    for s in S:
        for i,p in enumerate(ps):
            # look for gaps in the p-direction: s, s+e_p*a in S but s+e_p*j not, 0<j<a
            # only need to check: s in S, s+e_p not in S, but s+e_p*a in S for some a>=2
            t = list(s); t[i]+=1
            if tuple(t) in S: continue
            for a in range(2, 4*N):
                t[i]+=1
                if tuple(t) in S:
                    bad=(k,p,s,a); break
                if t[i] > 3*N: break
            if bad: break
        if bad: break
    print('n=%d |P_n|=%d %s' % (k, len(S), 'COUNTEREXAMPLE '+str(bad) if bad else 'ok'), flush=True)
    if bad: break
