# Q3798 companion: the two endpoint dimensions

This is outside [Caravenna–Cottini–Peccati, Question 2, p. 14](https://arxiv.org/pdf/2510.00748v2#page=14),
which assumes the strict inequality 1 < α < d. With #117, it gives an
existence classification for the unit-weight problem on the closed
range: an irreducible Gaussian-input CLT exists for every 1 ≤ α < d,
and no Gaussian-input CLT exists at α = d. Here d ≥ 3 is fixed.
We use their Definitions 2.1 and 2.8 and constant weights throughout.

## 1. Dimension one: an expander construction

Take a family of simple cubic graphs G on n vertices (n going to infinity
along the family) with uniform edge expansion h>0: every subset S of
at most half the vertices has at least h|S| edges to its complement.
Such a family follows from [Friedman's second eigenvalue theorem](https://doi.org/10.1090/memo/0910):
take 3-regular graphs whose nontrivial second adjacency eigenvalue
is bounded above by 3−ε, then apply the Laplacian Rayleigh inequality
to the centered indicator of S. This yields h=ε/2.

Introduce one coordinate for each graph edge, and d−3 private coordinates
for each graph vertex. For each graph vertex v, define a d-element
hyperedge H_v consisting of its three incident graph-edge coordinates
and its own private coordinates. These sets are distinct: at most
one coordinate is shared by any two vertices. The number of coordinates
is N=(d−3/2)n. Symmetrizing the supports gives d!n ordered hyperedges.
Each coordinate belongs to at most two H_v, so any product box
A_1×⋯×A_d contains at most 2(d−1)! |A_1| ordered edges. This gives the
required upper bound with α=1; the global count provides the lower
bound. Enumerating the family in increasing order and renaming the
coordinates as [N] meets the source's indexing convention.

Let X_a be the independent standard Gaussian coordinates. The
normalized sum is Z=n^(-1/2) Σ_v Y_v, where Y_v=∏_{a∈H_v} X_a.
The summands are centered and have variance one; distinct ones are
uncorrelated because some coordinate appears just once. G is a
dependency graph: whenever two groups of centers have no edge
between them, their coordinate sets are disjoint. For fixed k≥3
the joint cumulant of a tuple (Y_{v1},…,Y_{vk}) is zero unless its
distinct centers induce a connected subgraph. This follows from
additivity of the formal logarithm of the joint moment series under
splitting into independent groups, using only finitely many moments.
There are O_k(n) connected tuples: choose a first vertex and then
at most k−1 neighbors of already chosen vertices along a spanning
tree, allowing repetitions and permutations. Their joint cumulants
are bounded uniformly in n by the finite-order moment–cumulant formula
and Hölder, since Y_v has a fixed distribution. Hence the k-th
cumulant of Z is O_k(n^(1−k/2)). Its mean is zero and variance one.
The moment–cumulant formula gives convergence of all moments to the
standard Gaussian moments; the Gaussian is moment determinate, so
Z converges in law. The same CLT holds for any i.i.d. centered unit
variance inputs by the source's Theorem 3.1.

To check irreducibility, take arbitrary disjoint coordinate blocks.
Let S_i be the graph centers whose entire hyperedge is in block i;
let M be the missed centers. No graph edge joins S_i to S_j for i≠j:
its coordinate would have to belong to both blocks. If all |S_i|≤n/2,
expansion and degree three give h(n−|M|)≤Σ_i e(S_i,M)≤3|M|.
Thus if |M|=o(n), there must be some S_i with size >n/2.
Apply expansion to its complement to get
h(n−|S_i|)≤e(S_i,M)≤3|M|. One block therefore retains
1−o(1) of the hyperedges whenever the blocks collectively retain
1−o(1). They cannot all carry vanishing variance fractions.

## 2. Full dimension: an obstruction in every order d≥2

Suppose a sequence uses m unordered d-edges on N coordinates and all
weights one. For m>0, write its normalized sum as the multiple Wiener
integral I_d(f) on the orthonormal coordinate basis. On tuples that
order a retained edge f=1/(d! √m), and otherwise f=0. Thus the variance
is one and the sum of all kernel entries is √m.

Define the contraction matrix B(v,w)=Σ_I f(v,I)f(w,I), where I ranges
over all ordered (d−1)-tuples (zero entries are harmless). Twice applying
Cauchy–Schwarz yields
```
N ||B||_F ≥ Σ_{v,w} B(v,w)
 = Σ_I (Σ_v f(v,I))²
 ≥ (Σ_{v,I} f(v,I))² / N^(d−1)
 = m / N^(d−1).
```
Consequently ||f ⊗_{d−1} f||_F ≥ m/N^d. The
[Nualart–Peccati theorem](https://doi.org/10.1214/009117904000000621)
requires this contraction to tend to zero under convergence to a
standard Gaussian in fixed chaos order d≥2. Thus m=o(N^d) is
necessary for any unit-weight Gaussian-input CLT. Dimension α=d
requires a positive lower bound on m/N^d, a contradiction. This is
not a claim about kernels with arbitrary sign cancellations or
about convergence for one special non-Gaussian input law.

## Context and credit

The [source v2](https://arxiv.org/html/2510.00748v2) already gives
bounded-degree graph expanders in §3.4, the d=2 regular dense
obstruction in Remark 3.2(2), and higher-order examples of a different
dimension (e.g. Example 5.9). The present companion uses the graph's
edge coordinates as variables rather than its vertices and gives a
direct all-order contraction bound. The chart of achievable α relies
on #117 for 1<α<d. This supplement uses classical tools and is kept
outside the original catalog tally. Exact priority has not been
certified; no independent publication review or formal proof is claimed.
