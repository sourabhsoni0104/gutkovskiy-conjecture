# Search log: how the conjecture was chosen (28 Nov 2026)

**Final outcome: Gutkovskiy's 2017 conjecture on OEIS A230823 was proved. See `README.md` and `paper/`.**
The log below records the candidates examined before that one. Several turned out to have been resolved by others
in November 2026. Exploratory scripts are in `scripts/`.

## Candidates examined

| Conjecture | Outcome |
|---|---|
| OEIS A402341 (Hussain, 17 Nov 2026): for even n, v2(central coeff of (1+x+...+x^15)^n) = s2(15n/2) | **Proved here**, generalised (below). But already proved last week: Zenodo record 24552348, Lean repos `257-1807/oeis-a402341`, `ndesmo/leaning` PR #98. Disqualified. |
| OEIS A370092 (Bala 2024): a(n) mod k eventually periodic with period dividing phi(k) | Proof strategy found (below). Already proved in Lean: GitHub `anshM123/OEIS-A370092`. Disqualified. |
| Bala, factor-free Dyck words (A274052 etc.) | Follows from Duchon (2000, Thm 9) + Bizley (1954). Not open. |
| A354766 (Mallows), A380275 (Kotesovec), A296056 (Richardson) | Already resolved (Zenodo 2026; Zenodo 2026; arXiv:2005.08939). |
| A215926 (Marcus) | Appears to imply the open almost-perfect-number problem. Too hard. |
| **A060957** (Ang 2020): subset products of {1..n} are p-convex | **Still open.** Verified to n = 22 (`scripts/subset_products.py`). Induction step proved except when every representation of M/w uses the full p-column below n. |
| arXiv:2611.33575 (Mandrick–Tenner–Vatter Conj. 8.5, 24 Nov 2026): cycle type is an inversion-graph invariant on Av(3421, 4312) | Full proof found here. Every non-monotone block in a simple inflation has shift 0 (layered) or ±1, and Av(231,4312) is the set of direct sums of 1 ⊖ (layered). All lemmas were machine-checked up to length 10. But the-omega-institute/trureturing issues #34457/#34822 already reported a Lean-checked proof on 26–27 Nov 2026. Disqualified. |
| **OEIS A230823** (Gutkovskiy 2017): continued fraction for modified skew Dyck paths | **Proved. This is the final result.** |

## Proof found for A402341 (general form)
Let R(x) = prod_j (1+x^{2^j})^{c_j}, D = deg R. Then v2(sum_i [x^i]R^2) = s2(D).
1. Substitute x = y^2, t = y + 1/y: R(y^2) = y^D t^D H(t^-2) with H(w) = prod h_j^{c_j}, h_0 = 1, h_{j+1} = h_j^2 - 2w^{2^j}.
2. Class C = {1 + sum f_l w^l : v2(f_l) >= s2(l)} is closed under products, and contains every h_j.
3. If H is in C, then every coefficient of H^2 at w^i (i >= 1) has v2 >= s2(i)+1 (pair up terms; middle term f_{i/2}^2 has v2 >= 2 s2(i)).
4. [x^D]R^2 = sum_i [w^i]H^2 * binom(2(D-i), D-i). The i = 0 term has v2 exactly s2(D). Every other term has v2 >= s2(i)+1+s2(D-i) >= s2(D)+1.
Checked numerically for q = 2..32 (`scripts/lemma_test.py`, `scripts/central_v2.py`).

## Proof strategy found for A370092
a(n) = sum_k c_k S(n,k) with c_k = k! [t^k] (1+t)/(1-t^2-t^3/2) in Z.
- Odd primes: the standard j^n argument.
- Powers of 2: (i) S(n+2^w,k) = S(n,k) mod 2^{w+2-ceil(log2 k)} for large n, via divided differences of x^{2^w} at the nodes 1/i (i odd); (ii) v2(c_k) >= ceil(log2 k) - 1 for k >= 4; (iii) k = 3 explicitly.

## Lesson from the search
By late November 2026, AI-assisted groups were resolving conjectures within days. They worked from the formal benchmark lists (OEIS Open, google-deepmind/formal-conjectures), from new OEIS entries, and, via the-omega-institute/trureturing preregistrations, from new arXiv papers.
The conjecture that was finally proved is an older (2017), little-known OEIS conjecture that appears in none of those lists.
