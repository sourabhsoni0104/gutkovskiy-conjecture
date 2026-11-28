# Proof of Gutkovskiy's continued-fraction conjecture for modified skew Dyck paths (OEIS A230823)

**Result: proved.** The conjecture had been open since 2017. On 28 Nov 2026 the OEIS still listed it as "(conjecture)", and searches found no proof (see the status section below).

## The conjecture

A *modified skew Dyck path* (OEIS [A230823](https://oeis.org/A230823), Scambler & Heinz, 2013):

* is a lattice path in the first quadrant from the origin to the x-axis;
* uses the steps U=(1,1), D=(1,-1) and A=(-1,1);
* never has an A-step and a D-step consecutively, so it never runs back along the segment it just traversed.

The counts by semilength begin 1, 1, 2, 6, 20, 73, 281, 1124, ...

**Conjecture (I. Gutkovskiy, OEIS A230823, 8 June 2017).**

$$\sum_{n\ge0} a(n)x^n=\cfrac{1}{1-\cfrac{x}{1-\cfrac{x+x^2}{1-\cfrac{x+x^2+x^3}{1-\cdots}}}}$$

## What is proved (`paper/a230823_proof.pdf`)

**Theorem.** Fix n and k. The modified skew Dyck paths of semilength n with exactly k A-steps are as many as the perfect matchings with n−k arcs and k nestings (equivalently, k crossings). Equivalently,

$$\sum_{n,k} a(n,k)\,t^{n-k}q^k=\sum_M t^{|M|}q^{\mathrm{ne}(M)}=\cfrac{1}{1-\cfrac{t[1]_q}{1-\cfrac{t[2]_q}{1-\cdots}}}.$$

Setting t = q = x gives the conjecture. As a by-product, the triangle [A274404](https://oeis.org/A274404) gets a combinatorial meaning: its entries are Touchard–Riordan coefficients.

### Proof outline

1. **Column encoding (Lemma 4).** Cut the path at its U-steps. Each segment between U-steps is a pure run of A's or of D's. The heights at the cut points form a sequence 0 = h₀, h₁, …, h_u = 0 with 0 ≤ h_c ≤ 2c, and every such sequence occurs. The number of A-steps is Σ (h_c − h_{c−1} − 1)⁺.
2. **Transfer vectors (Lemma 5).** The column vectors v_c(j) are determined by two boundary values and a second-order difference relation.
3. **Matchings by the enclosure of the first arc (Lemmas 6–7).** Let A_m(r) be the nesting-weighted number of matchings of [2m] whose first arc encloses exactly r points. These numbers satisfy the same relations. The argument uses:
   * Hermite histories;
   * the formula A_m(r) = q^{r/2}⟨x^r, x^{2m−2−r}⟩ in the q-Hermite basis;
   * a three-line bilinear identity.
4. **Conclusion.** Summing gives Σ_M q^{ne(M)}. Flajolet's continued-fraction theorem then gives the stated fraction.

## Verification (`verification/`)

```
python3 verification/verify_a230823.py 120      # ~9 s
python3 verification/verify_hermite_identity.py # <1 s
```

Both scripts use only the Python standard library and exact integer arithmetic. They check:

* direct path enumeration against the column model;
* the continued fraction to x^120 (it was also checked to x^140 during the work);
* the refined statement (k A-steps correspond to k nestings);
* Lemma 6 by brute force over matchings;
* the recurrence relations;
* the bilinear identity, exactly;
* the OEIS data of A230823 and A274404.

All checks pass.

## Status and novelty checks (28 Nov 2026)

* OEIS A230823, revision 29 (last edited 2022-06-16), still says "(conjecture)".
* It is not in the OEIS Open benchmark (492 Lean-formalized OEIS conjectures).
* It is not in the OEIS folder of google-deepmind/formal-conjectures.
* There is no preregistration issue in the-omega-institute/trureturing, and no GitHub issue anywhere mentions A230823.
* Web and arXiv searches turned up no proof, including H. Prodinger's papers on skew Dyck paths.

## Other files

* `SEARCH_LOG.md`: how the conjecture was chosen. Several earlier candidates were dropped because others had already resolved them in Nov 2026:
  * OEIS A402341 and A370092;
  * Mandrick–Tenner–Vatter Conjecture 8.5.
* `scripts/`: exploratory scripts from the search: OEIS/arXiv scanners and experiments on the discarded candidates.
