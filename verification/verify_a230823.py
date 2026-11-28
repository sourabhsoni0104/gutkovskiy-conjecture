#!/usr/bin/env python3
"""
Independent computer checks for the proof of Gutkovskiy's conjecture on OEIS A230823
(modified skew Dyck paths).  Pure Python 3, exact integer arithmetic, no third-party packages.

Checks
  1. Direct enumeration of modified skew Dyck paths (OEIS definition, step by step) agrees with
     the column-sequence model of Section 2, refined by the number of A-steps.            (n <= 11)
  2. The column model (fast transfer-matrix count) agrees with the conjectured continued fraction
     1/(1 - x/(1 - (x+x^2)/(1 - (x+x^2+x^3)/(1 - ...))))                                   (n <= NMAX)
  3. Refined statement: #paths with semilength n and k A-steps = #perfect matchings with n-k arcs
     and k nestings (brute force over matchings).                                         (n <= 10)
  4. Lemma 3: column transfer vectors v_c(j) = nesting-weighted counts of matchings of [2c+2] whose
     first arc encloses j points (brute force over matchings).                             (c <= 5)
  5. The second-order relation (R) and the boundary relation for both families.            (c <= 5)
  6. Comparison with the OEIS data of A230823 (27 terms) and with rows 0..12 of A274404.

Usage: python3 verify_a230823.py [NMAX]     (default NMAX = 120)
"""
import sys
from collections import Counter, defaultdict

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 120

# ---------------------------------------------------------------------------------------------
# polynomials in one variable are dicts {exponent: integer coefficient}
def padd(p, r, shift=0, mult=1):
    for e, c in r.items():
        p[e + shift] = p.get(e + shift, 0) + mult * c
    return p
def pclean(p): return {e: c for e, c in p.items() if c != 0}

# ---------------------------------------------------------------------------------------------
# 1. direct enumeration of modified skew Dyck paths: steps U=(1,1), D=(1,-1), A=(-1,1),
#    stay in x>=0, y>=0, end on y=0, no AD or DA (the A and D steps may not overlap).
def paths_by_A(n):
    """Counter k -> number of modified skew Dyck paths with 2n steps and k A-steps."""
    out = Counter()
    def rec(steps, x, y, last, nA):
        if steps == 2 * n:
            if y == 0: out[nA] += 1
            return
        if y > 2 * n - steps: return
        rec(steps + 1, x + 1, y + 1, 'U', nA)
        if last != 'D' and x > 0: rec(steps + 1, x - 1, y + 1, 'A', nA + 1)
        if last != 'A' and y > 0: rec(steps + 1, x + 1, y - 1, 'D', nA)
    rec(0, 0, 0, '', 0)
    return out

def column_model_by_A(n):
    """Counter k -> number of sequences 0=h_0,h_1,...,h_u=0 with 0<=h_c<=2c, u = n-k,
    sum_c (h_c - h_{c-1} - 1)^+ = k."""
    out = Counter()
    for u in range(0, n + 1):
        k = n - u
        if u == 0:
            if n == 0: out[0] += 1
            continue
        # dp over columns: state (h, excess)
        cur = {(0, 0): 1}
        for c in range(1, u):
            nxt = defaultdict(int)
            for (h, e), cnt in cur.items():
                for h2 in range(0, 2 * c + 1):
                    e2 = e + max(0, h2 - h - 1)
                    if e2 <= k: nxt[(h2, e2)] += cnt
            cur = nxt
        out[k] += sum(cnt for (h, e), cnt in cur.items() if e == k)  # last column goes to 0 freely
    return out

ok1 = True
for n in range(0, 12):
    if paths_by_A(n) != column_model_by_A(n):
        ok1 = False; print('  check 1 FAILED at n =', n)
print('check 1 (paths <-> column sequences, refined by #A), n<=11:', 'OK' if ok1 else 'FAIL')

# ---------------------------------------------------------------------------------------------
# 2. fast count via the column model vs the continued fraction, to O(x^NMAX)
a = [0] * (NMAX + 1); a[0] = 1
# a(n) = sum_u [x^{n-u}] W_u(x); compute W_u(x) truncated, via transfer vectors v_c (polys truncated)
v = [{0: 1}]                         # v_0
for u in range(1, NMAX + 1):
    W = {}
    for p in v: padd(W, p)           # W_u = sum_j v_{u-1}(j)
    for e, cnt in W.items():
        if u + e <= NMAX: a[u + e] += cnt
    # next transfer vector v_u(j) = sum_i v_{u-1}(i) x^{(j-i-1)^+}, j in [0, 2u]; truncate degrees
    budget = NMAX - u - 1
    if budget < 0: break
    nv = []
    for j in range(0, 2 * u + 1):
        p = {}
        for i, vi in enumerate(v):
            sh = max(0, j - i - 1)
            if sh > budget: continue
            for e, cnt in vi.items():
                if e + sh <= budget: p[e + sh] = p.get(e + sh, 0) + cnt
        nv.append(p)
    v = nv

def series_mul(f, g, N):
    r = [0] * (N + 1)
    for i, x in enumerate(f):
        if x:
            for j in range(N + 1 - i): r[i + j] += x * g[j]
    return r
def series_inv(f, N):  # f[0] = 1
    r = [0] * (N + 1); r[0] = 1
    for n in range(1, N + 1): r[n] = -sum(f[k] * r[n - k] for k in range(1, n + 1))
    return r
F = [1] + [0] * NMAX
for k in range(NMAX + 1, 0, -1):   # c_k = x + ... + x^k has order 1, so depth NMAX+1 is exact mod x^{NMAX+1}
    ck = [0] + [1 if d <= k else 0 for d in range(1, NMAX + 1)]
    t = series_mul(ck, F, NMAX); t = [-x for x in t]; t[0] += 1
    F = series_inv(t, NMAX)
ok2 = (a == F)
print('check 2 (column model = continued fraction), n<=%d:' % NMAX, 'OK' if ok2 else 'FAIL')

# ---------------------------------------------------------------------------------------------
# matchings
def matchings(m):
    def rec(rem):
        if not rem: yield (); return
        x = rem[0]
        for i in range(1, len(rem)):
            for rest in rec(rem[1:i] + rem[i + 1:]): yield ((x, rem[i]),) + rest
    yield from rec(tuple(range(2 * m)))
def ne(M): return sum(1 for (a1, b1) in M for (a2, b2) in M if a1 < a2 < b2 < b1)

# 3. refined statement
ok3 = True
nest_dist = {m: Counter(ne(M) for M in matchings(m)) for m in range(0, 7)}
for n in range(0, 11):
    lhs = paths_by_A(n)
    rhs = Counter({k: nest_dist[n - k][k] for k in range(0, n + 1) if n - k in nest_dist and nest_dist[n - k][k]})
    # for n-k > 6 the nestings count k must be computed too; restrict to available arcs counts
    if any(n - k > 6 for k in lhs if lhs[k]):
        lhs = Counter({k: c for k, c in lhs.items() if n - k <= 6})
    if lhs != rhs: ok3 = False; print('  check 3 FAILED at n =', n, lhs, rhs)
print('check 3 (k A-steps <-> k nestings with n-k arcs), all (n,k) with n<=10 and n-k<=6:', 'OK' if ok3 else 'FAIL')

# ---------------------------------------------------------------------------------------------
# 4. & 5. Lemma: v_c(j) = A_{c+1}(j), and relations
def A_table(m):
    """A_m(r) for r in [0, 2m-2]: nesting-weighted matchings of [2m] whose first arc encloses r points."""
    T = [dict() for _ in range(2 * m - 1)]
    for M in matchings(m):
        r = [arc for arc in M if arc[0] == 0][0][1] - 1
        T[r][ne(M)] = T[r].get(ne(M), 0) + 1
    return T
ok4 = True; ok5 = True
v = [{0: 1}]
prevA = A_table(1)
for c in range(1, 6):
    nv = []
    for j in range(0, 2 * c + 1):
        p = {}
        for i, vi in enumerate(v): padd(p, vi, shift=max(0, j - i - 1))
        nv.append(pclean(p))
    v = nv
    A = A_table(c + 1)
    if [pclean(x) for x in A] != v: ok4 = False; print('  check 4 FAILED at c =', c)
    # relations for A: A(0) = A(1) = sum_i A_c(i);  A(j+1) - (1+q)A(j) + qA(j-1) = (q-1) A_c(j-1)
    S = {}
    for p in prevA: padd(S, p)
    if pclean(A[0]) != pclean(S) or pclean(A[1]) != pclean(S): ok5 = False
    for j in range(1, 2 * c):
        lhs = {}
        padd(lhs, A[j + 1]); padd(lhs, A[j], mult=-1); padd(lhs, A[j], shift=1, mult=-1); padd(lhs, A[j - 1], shift=1)
        rhs = {}
        padd(rhs, prevA[j - 1], shift=1); padd(rhs, prevA[j - 1], mult=-1)
        if pclean(lhs) != pclean(rhs): ok5 = False; print('  check 5 FAILED at c, j =', c, j)
    prevA = A
print('check 4 (Lemma 3: v_c = A_{c+1}), c<=5:', 'OK' if ok4 else 'FAIL')
print('check 5 (boundary and second-order relation for A), c<=5:', 'OK' if ok5 else 'FAIL')

# ---------------------------------------------------------------------------------------------
# 6. OEIS data
A230823 = [1,1,2,6,20,73,281,1124,4627,19474,83421,362528,1594389,7083078,31738724,143281473,651048571,
           2975243348,13665866849,63055369522,292130900461,1358415528683,6337824891559,29660089051015,
           139193062791189,654903798282528,3088627236146085]
A274404_rows = [[1],[1],[2],[5,1],[14,6],[42,28,3],[132,120,28,1],[429,495,180,20],[1430,2002,990,195,10],
                [4862,8008,5005,1430,165,4],[16796,31824,24024,9009,1650,117,1],
                [58786,125970,111384,51688,13013,1617,70],[208012,497420,503880,278460,89180,16016,1386,35]]
ok6 = a[:len(A230823)] == A230823
rows_ok = True
for n, row in enumerate(A274404_rows):
    c = paths_by_A(n)
    if [c[k] for k in range(len(row))] != row or sum(c.values()) != sum(row): rows_ok = False
print('check 6 (OEIS A230823 data, 27 terms; A274404 rows 0..12):', 'OK' if (ok6 and rows_ok) else 'FAIL')

allok = ok1 and ok2 and ok3 and ok4 and ok5 and ok6 and rows_ok
print('\nALL CHECKS PASSED' if allok else '\nSOME CHECK FAILED')
sys.exit(0 if allok else 1)
