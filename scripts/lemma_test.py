from math import comb
def v2(x):
    if x==0: return 10**9
    x=abs(x); r=0
    while x%2==0: x//=2; r+=1
    return r
def s2(x): return bin(x).count('1')
def polmul(a,b,maxdeg=None):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x==0: continue
        for j,y in enumerate(b):
            r[i+j]+=x*y
    return r
for k in range(1,6):
    q=2**k
    F=[(-1)**l*comb(q-1-l,l) for l in range((q-1)//2+1)]
    ok1=all(v2(F[l])==s2(l) for l in range(1,len(F)))
    # lemma: for even n, v2([w^i]F^n) >= s2(i)+1 for i>=1
    worst=None; bad=[]
    P=[1]
    for n in range(1,41):
        P=polmul(P,F)
        if n%2==0:
            for i in range(1,len(P)):
                if P[i]!=0 and v2(P[i]) < s2(i)+1:
                    bad.append((n,i,v2(P[i]),s2(i)))
    # check full identity a(n) = sum d_i binom(2(N-i),N-i)
    P=[1]; idok=True
    for n in range(1,13):
        P=polmul(P,F)
        if n%2==0:
            N=(q-1)*n//2
            a=sum(P[i]*comb(2*(N-i),N-i) for i in range(min(len(P),N+1)))
            # direct
            c=[1]
            for _ in range(n):
                c=polmul(c,[1]*q)
            if c[N]!=a: idok=False
    print(f'q={q}: v2(binom(q-1-l,l))==s2(l): {ok1}; lemma violations (n<=40 even): {len(bad)} {bad[:5]}; identity ok: {idok}')
