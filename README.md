# Erdős Problem #142 — 6-AP-free witnesses at N=260 and N=300 (PARTIAL)

**Outcome: finite partial result only. No complete solution, nothing
prize-eligible.** Erdős #142 ($10,000 prize, open) asks for an asymptotic
formula for r_k(N), the largest subset of {1,…,N} with no nontrivial
k-term arithmetic progression, for every k. This package does not address
the asymptotics and claims no prize.

## Result (lower bounds only, no optimality)

Explicit 6-term-AP-free sets (`witness_260.json`, `witness_300.json`):

- r_6(260) ≥ 153 (153-element subset of [1,260], no 6-term AP);
- r_6(300) ≥ 168 (168-element subset of [1,300], no 6-term AP).

Derived prefix bounds from the N=260 witness: r_6(245)≥141,
r_6(250)≥145, r_6(255)≥149, r_6(260)≥153; from the N=300 witness:
r_6(265)≥148, r_6(270)≥149, r_6(275)≥153, r_6(280)≥156, r_6(285)≥159,
r_6(290)≥162, r_6(295)≥165, r_6(300)≥168. Densities 153/260≈0.588 and
168/300=0.56; these extend the located witness table beyond N=240
(own r_6(220)≥129, r_6(240)≥141, 2026-12-27), they do not improve any
bound at N≤240 and no optimality is claimed. Attempts at 154@260,
164–166@280, 171–176@300 reached penalty ≥1 (annealing, see logs.txt);
no upper bound is asserted.

## Novelty check (2026-12-28, before computing and rechecked before
publishing; dated negative search, not a priority proof)

- OEIS A003005 read directly 2026-12-28 including Links and b-file:
  exact table (Cariboni) ends at n=147, a(147)=95; Links list no
  r_6 table beyond that.
- Kawane (Zenodo Dec 2026; EPAD PARTIAL 2026-12-07): beyond-OEIS
  witnesses r_6(151..154)≥96..98, asymptotic tower work; no witness
  beyond N=154 located there.
- Iban Ameztoy (EPAD VERIFIED 2026-12-27, jh0zs1): twelve lower bounds
  up to r_6(200)≥121. EPAD Dec-2026 #142 submissions located otherwise
  are asymptotic/counting work (Rosa, Donahue, Kawane).
- Zenodo/DataCite web searches 2026-12-28 for Erdős #142 / r_6:
  asymptotic/counting deposits only, no r_6 witness at N>240 located.
  teorth/erdosproblems: no r_6 table issue located. Own prior package
  (2026-12-27) gave r_6(240)≥141, the largest N located.
- Hence the N=245..300 bounds above were not located in those sources
  on 2026-12-28. Someone may hold better unpublished witnesses.

## Method

CP-SAT (OR-Tools, `search142.py`): binary x_1..x_N, Σ_{i=0..5} x_{a+id}≤5
per 6-term AP, x_1=1, cardinality-primary weighted objective, hinted by
the N=240 witness, 240 s caps, 2 workers, nice -n 10: FEASIBLE 148@260
and 168@300. Swap annealing at fixed size (`anneal.c`, penalty = number
of 6-APs in the set, seeds in logs.txt) improved 260 to 152 then 153
(penalty 0). The witnesses, not the solvers, are the evidence.

## Verification

```
./run.sh
```
`verify.py` (stdlib) enumerates every (a,d) 6-AP in [1,N] and checks
none lies in the set, plus negative controls ({1..6}, {1,3,5,7,9,11},
[1..30] detected). `alt_verify.py` is an independent second
implementation enumerating (first,last) pairs with d=(last−first)/5,
plus planted-AP mutation control. Both PASS on both witnesses;
clean-copy run PASS. SHA256SUMS lists all files.

## Authorship and AI disclosure

Signed: David Balsa <davidbp87@gmail.com>. Publication consent: yes.
Produced with Muse (Meta), model Muse Spark 1.3, including adversarial
self-review. David authorised the work and publication; he has not
personally checked the mathematics. Not human peer reviewed.
