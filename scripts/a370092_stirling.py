from fractions import Fraction as Fr
from math import factorial
def v2(x):
    if x == 0: return 99
    if isinstance(x, Fr):
        return v2(x.numerator) - v2(x.denominator)
    x = abs(x); r = 0
    while x % 2 == 0: x //= 2; r += 1
    return r
K = 40
# g_k = [t^k] (1+t)/(1 - t^2 - t^3/2)
inv = [Fr(0)]*(K+1); inv[0] = Fr(1)
for k in range(1, K+1):
    inv[k] = (inv[k-2] if k >= 2 else Fr(0)) + (inv[k-3]/2 if k >= 3 else Fr(0))
g = [inv[k] + (inv[k-1] if k >= 1 else Fr(0)) for k in range(K+1)]
c = [g[k]*factorial(k) for k in range(K+1)]
assert all(x.denominator == 1 for x in c)
print('k : d_k=-v2(g_k), v2(c_k)')
print([(k, -v2(g[k]), v2(c[k])) for k in range(K+1)])
# Stirling numbers S(n,k) for n up to NMAX
NMAX = 300
S = [[0]*(K+1) for _ in range(NMAX+1)]
S[0][0] = 1
for n in range(1, NMAX+1):
    for k in range(1, min(n, K)+1):
        S[n][k] = k*S[n-1][k] + S[n-1][k-1]
# check a(n) = sum c_k S(n,k) against recurrence values
import json
a = [int(x) for x in json.load(open('a370092.json'))]
for n in range(0, 30):
    assert a[n] == sum(c[k]*S[n][k] for k in range(min(n,K)+1)), n
print('representation a(n)=sum c_k S(n,k) verified for n<30')
# For each e, k: min over n in [n0, n0+span) of v2(S(n+2^(e-1),k)-S(n,k))
for e in range(2, 8):
    N = 2**(e-1)
    row = []
    for k in range(1, 25):
        n0 = e + 12
        m = min(v2(S[n+N][k]-S[n][k]) for n in range(n0, NMAX-N))
        row.append((k, m, m + v2(c[k])))
    bad = [(k, m, tot) for (k, m, tot) in row if tot < e]
    print(f'e={e}: (k, min v2 dS, v2(c_k)+min) ->', row[:12], ' VIOLATIONS:', bad)
