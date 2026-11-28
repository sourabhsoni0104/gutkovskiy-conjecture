# test: v2(central coeff of (1+x+...+x^(2^k-1))^n) vs s2((2^k-1)n/2) for even n
def polypow_coeffs(m, n):
    # coefficients of (1+...+x^(m-1))^n
    c=[1]
    for _ in range(n):
        new=[0]*(len(c)+m-1)
        # convolution with all-ones of length m via prefix sums
        s=0
        for i in range(len(new)):
            if i < len(c): s+=c[i]
            if i-m >= 0 and i-m < len(c): s-=c[i-m]
            new[i]=s
        c=new
    return c
def v2(x):
    x=abs(x); r=0
    while x%2==0: x//=2; r+=1
    return r
def s2(x): return bin(x).count('1')
for k in range(1,6):
    m=2**k
    bad=[]
    for n in range(2,121,2):
        c=polypow_coeffs(m,n)
        N=(m-1)*n//2
        if v2(c[N])!=s2(N): bad.append((n,v2(c[N]),s2(N)))
    print('k',k,'mismatches for even n<=120:',bad[:8], len(bad))
