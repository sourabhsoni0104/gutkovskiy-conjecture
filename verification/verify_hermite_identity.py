#!/usr/bin/env python3
"""
Exact check of the two algebraic ingredients of Lemma 3 (Section 4 of the write-up), using
polynomials in s = q^(1/2) with integer coefficients (pure Python, no third-party packages).

  (a) A_m(r) = q^{r/2} < x^r , x^{2m-2-r} >   for m <= 5 (brute force over matchings), where
      x^L = sum_b p_L(b) H_b  with  x H_b = H_{b+1} + [b]_q H_{b-1},  and
      < sum r_b H_b , sum t_b H_b > = sum_b [b]_q! q^{-b/2} r_b t_b .
  (b) q<x^2 H_a, H_b> - (1+q) q^{1/2} <x H_a, x H_b> + q<H_a, x^2 H_b> = (q-1)<H_a, H_b>  for a,b <= 10.

Laurent polynomials in s are dicts {exponent: coefficient}.
"""
from collections import Counter

def add(p, r, mult=1):
    out = dict(p)
    for e, c in r.items(): out[e] = out.get(e, 0) + mult * c
    return {e: c for e, c in out.items() if c}
def mul(p, r):
    out = {}
    for e1, c1 in p.items():
        for e2, c2 in r.items(): out[e1 + e2] = out.get(e1 + e2, 0) + c1 * c2
    return {e: c for e, c in out.items() if c}
def mono(e, c=1): return {e: c}
def qint(n): return {2 * i: 1 for i in range(n)}          # [n]_q in s-exponents (q = s^2)
def qfact(n):
    r = {0: 1}
    for i in range(1, n + 1): r = mul(r, qint(i))
    return r
def mulx(vec):  # vec: {b: poly}  representing sum_b vec[b] H_b ; returns x * vec
    out = {}
    for b, p in vec.items():
        out[b + 1] = add(out.get(b + 1, {}), p)
        if b >= 1: out[b - 1] = add(out.get(b - 1, {}), mul(qint(b), p))
    return {b: p for b, p in out.items() if p}
def xpow(L):
    vec = {0: {0: 1}}
    for _ in range(L): vec = mulx(vec)
    return vec
def form(r, t):
    out = {}
    for b in r:
        if b in t: out = add(out, mul(mul(qfact(b), mono(-b)), mul(r[b], t[b])))
    return out

def matchings(m):
    def rec(rem):
        if not rem: yield (); return
        x = rem[0]
        for i in range(1, len(rem)):
            for rest in rec(rem[1:i] + rem[i + 1:]): yield ((x, rem[i]),) + rest
    yield from rec(tuple(range(2 * m)))
def ne(M): return sum(1 for (a1, b1) in M for (a2, b2) in M if a1 < a2 < b2 < b1)

ok_a = True
for m in range(1, 6):
    brute = [Counter() for _ in range(2 * m - 1)]
    for M in matchings(m):
        r = [arc for arc in M if arc[0] == 0][0][1] - 1
        brute[r][ne(M)] += 1
    for r in range(2 * m - 1):
        formula = mul(mono(r), form(xpow(r), xpow(2 * m - 2 - r)))
        bf = {2 * k: c for k, c in brute[r].items()}
        if formula != bf: ok_a = False; print('(a) mismatch at m, r =', m, r)
print('(a) Hermite-history formula for A_m(r), m <= 5:', 'OK' if ok_a else 'FAIL')

ok_b = True
q = {2: 1}
for a_ in range(0, 11):
    for b_ in range(0, 11):
        Ha = {a_: {0: 1}}; Hb = {b_: {0: 1}}
        lhs = mul(q, form(mulx(mulx(Ha)), Hb))
        lhs = add(lhs, mul(add({0: 1}, q), mul(mono(1), form(mulx(Ha), mulx(Hb)))), mult=-1)
        lhs = add(lhs, mul(q, form(Ha, mulx(mulx(Hb)))))
        rhs = mul(add(q, {0: 1}, mult=-1), form(Ha, Hb))
        if lhs != rhs: ok_b = False; print('(b) fails at', a_, b_)
print('(b) bilinear identity on the basis, a, b <= 10:', 'OK' if ok_b else 'FAIL')
print('\nALL CHECKS PASSED' if (ok_a and ok_b) else '\nSOME CHECK FAILED')
