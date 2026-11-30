# Q3798: Irreducible Gaussian limits at every combinatorial dimension

**Source.** Francesco Caravenna, Francesca Cottini and Giovanni Peccati,
[On irreducible central limit theorems, arXiv:2510.00748v2](https://arxiv.org/pdf/2510.00748v2#page=14),
p. 14, (Q2), which begins: “Fix $d\ge 3$ and $\alpha\in(1,d)$. Is there a sequence”.
The three clauses ask for all weights one, combinatorial dimension alpha, and
the irreducible CLT. The definitions are on pp. 7 and 10.

**Result.** Yes, for every integer d >= 3 and every real 1 < alpha < d.
In fact the binomial d-uniform hypergraph of edge probability n^(alpha-d)
gives suitable deterministic realizations; its conditional Gaussian
fourth moment tends to 3 in probability over its support. No restriction
to dimensions of the form d/b is needed.

## 1. Support and normalization

Fix d and alpha. For n >= d put V_n=[n]; include each unordered d-element
subset independently with probability p=n^(alpha-d). Call the resulting
hypergraph H, with M edges, and let E be all d! orderings of each edge.
Thus E is symmetric, with distinct coordinates and all coefficients one.
For independent standard Gaussians X_i and M>0 the exact requested
normalization is
```
Z = (d! |E|)^(-1/2) sum_{v in E} prod_i X_{v_i}
  = M^(-1/2) sum_{e in H} Y_e,     Y_e = prod_{i in e} X_i.
```
Distinct square-free monomials are orthogonal in L², so the conditional
mean is zero and variance is one. Write e_H(S) for the number of
unordered edges contained in S. Standard binomial concentration gives
M >= c n^alpha with probability 1-o(1), for a constant c>0 depending on d.

## 2. Dimension and an anti-fragmentation estimate

If S has s elements, its expected edge count is at most
s^alpha (s/n)^(d-alpha). For an integer t >= mean, the elementary
binomial bound P(e_H(S)>=t) <= (e mean/t)^t follows by counting
t-subsets of retained edges (and is zero when t exceeds their number).
Choose a fixed K >= max(e²,4,4/(d-alpha)) and use t=ceil(K s^alpha).
The union bound over S of size s, using binom(n,s)<=(en/s)^s, is at most
```
exp{s(1+log(n/s)) - K s^alpha [1+(d-alpha)log(n/s)]}
 <= exp{-3s (1+log(n/s))}.
```
For each fixed s this tends to zero, and it is bounded by the summable
e^(-3s). Thus with probability 1-o(1), e_H(S)<=K |S|^alpha for all S.
For A_1,...,A_d put S=union A_i, so the number of ordered edges in
their box is <=d! K d^alpha (max |A_i|)^alpha. Together with the lower
bound on M this is precisely dimension alpha.

We also obtain a lower bound simultaneously for all sufficiently large
sets. Set beta=(alpha-1)/(2d)>0. Uniformly for s>=n^(1-beta) and large n,
the mean is >=c_d s^d p, with c_d>0 fixed. A binomial lower-tail bound
shows that the probability any such set has fewer than half its mean
is <=2^n exp(-c'_d n^(alpha-d beta))=o(1), since alpha-d beta>1.
In particular M is Theta(n^alpha), and the following applies to
any sequence of realizations meeting these upper and lower bounds.

Suppose disjoint blocks B_j each contain o(M) edges, uniformly in j.
If max_j |B_j|/n does not tend to zero, along a subsequence some block
contains at least epsilon n vertices, for fixed epsilon>0. The uniform
lower bound then supplies at least c''_d epsilon^d n^alpha edges in
it, a contradiction. Consequently all blocks have size o(n)
uniformly, and
```
sum_j e_H(B_j) <= K sum_j |B_j|^alpha
 <= K (max_j |B_j|)^(alpha-1) n = o(n^alpha) = o(M).
```
They cannot capture asymptotically all the variance. This proves
irreducibility directly, in fact the stronger arbitrarily-small-block
conclusion above. Equivalently, for ordinary irreducibility one may
invoke the source's Theorem 2.11(a) after the dimension estimate.

## 3. The missing fourth-moment estimate

Keep H fixed when taking Gaussian expectation. Let A(H) count unordered
pairs of distinct intersecting edges and let B(H) count ordered
quadruples of four distinct edges whose vertex multiplicities are
all even. Then
```
0 <= M² (E_X Z^4 - 3)
  <= (3^d - 3) M + 6(3^d - 1) A(H) + 3^d B(H).
```
To see this, expand the fourth power. At any vertex an odd multiplicity
kills the term. Four repetitions of one edge contribute 3^d; each
unordered two-edge pair used twice each has six orderings and expectation
3^{|e∩f|}, equal to 1 for disjoint edges. Subtracting
3 M² = 3 M + 6 binom(M,2) leaves exactly the diagonal and excess
pair terms. A triple edge and singleton cannot contribute when distinct:
even multiplicities would force their supports equal. In the pattern
2+1+1, cancelling the double edge mod 2 likewise forces the two
singletons equal. Finally, in a contributing quadruple of distinct
edges at most d vertices can have multiplicity four; each gives
factor 3 and all others give factor 1.

There are O_d(n^{2d-1}) possible intersecting pairs. Any even four-edge
configuration uses at most 2d vertices (there are 4d slots, each
appearing at least twice), so there are at most O_d(n^{2d}) candidate
quadruples, counting arbitrary incidences on those vertices. Edge
inclusion is independent on distinct unordered supports. Therefore
over H we have
```
E_H A(H) = O_d(n^{2d-1} p²) = O_d(n^{2alpha-1}),
E_H B(H) = O_d(n^{2d} p^4)  = O_d(n^{4alpha-2d}).
```
Define r_n = n^(-alpha) + n^(-1) + n^(-2(d-alpha)), which tends to
zero. The expected numerator upper bound before division by M² is
O_d(n^{2alpha} r_n), including E_H M. On M>=c n^alpha, Markov's
inequality thus bounds the probability that the conditional fourth
moment exceeds 3+sqrt(r_n) by O_d(sqrt(r_n)). Intersecting all good
events leaves positive probability for each sufficiently large n;
one may pick any such H_n separately, for example the first in
lexicographic order satisfying the inequalities. For the finitely
many small n set V_n to at least d vertices and take one edge,
adjusting fixed constants. No joint sampling or interchange of
Gaussian and hypergraph limits is needed.

Each resulting Z_n is in the same d-th Gaussian Wiener chaos: a
square-free product of d Gaussian coordinates is a product of d
first-degree Hermite polynomials. They can all be embedded in one
space with countably many Gaussian coordinates. Variance is one and
fourth moments tend to 3, so the
[Nualart–Peccati fourth-moment theorem](https://doi.org/10.1214/009117904000000621),
Theorem 1 in the paper, gives Z_n converging in distribution to N(0,1).
Together with Sections 1–2 this answers all three clauses of (Q2).

## Scope and priority check

The [current arXiv record](https://arxiv.org/abs/2510.00748) lists v2;
[Caravenna's current author copy](https://fcaraven.github.io/download/papers/Irreducible_CLT.pdf#page=14)
also leaves (Q2) open. The [author's publication list](https://fcaraven.github.io/research.html)
lists it as a preprint. No journal version or later exact-scope
answer turned up in the bounded search on 2026-11-29.

The Bernoulli support idea is credited to the source §2.4.3 and
its references Blei–Peres–Schmerl and Blei–Körner. The source already
establishes dimension as a sufficient condition for irreducibility,
all alpha for d=2, and special ratios d/b in higher degree.
Neither random dimension nor ordinary irreducibility by itself
implies the required CLT. The addition is the conditional
even-quadruple count for the symmetric d-uniform model, combined
with the classical fourth-moment theorem; the simple counts are
included rather than claiming a new CLT criterion. The earlier
[Caravenna–Cottini 2022 paper](https://doi.org/10.1214/22-EJP798)
focuses on CLTs via approximate independent blocks, not this
irreducible Bernoulli-support construction. Searches also surfaced
de Jong's [1996 random-hypergraph application](https://doi.org/10.1002/%28SICI%291098-2418%28199603%298%3A2%3C105%3A%3AAID-RSA2%3E3.0.CO%3B2-1)
and [Koike's general fourth-cumulant bounds](https://doi.org/10.1007/s10959-022-01156-2);
these provide criteria/related methods, not the fixed-support
all-alpha statement in the sources inspected. This is a complete
argument, not a claim of established priority or peer review.
