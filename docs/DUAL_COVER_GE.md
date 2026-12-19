# One-pass conflict extraction and a tight slack counterexample

Companion to DUAL_COVER.md; exact field arithmetic, positive costs.

## Circuit oracle

Given H_U lambda=-a_U, maintain a basis of the coefficient rows
encountered so far, using Gaussian elimination with provenance in the
original independent rows. When a new coefficient row reduces to
zero and its augmented RHS is nonzero, its expression in the prior
independent rows is unique. Retain its nonzero coefficients and the new
row. The support E is a minimal dependent row set (a row-matroid
circuit); its dependence has nonzero RHS, so E is a minimal inconsistent
system. Conversely every minimal inconsistent system is a row circuit:
choose a dependence c with c dot a != 0. Its support must be the whole
system. If there is another independent dependence d, subtract a
multiple of c to obtain a nonzero dependence d' with d' dot a=0;
subtract a multiple of d' from c to cancel a coordinate without
changing the nonzero RHS. This contradicts minimal inconsistency.

Thus one pass detects feasibility or produces a minimal conflict in
O(M nu^2) field operations (coefficient and basis-provenance vectors
have length O(nu)). Maintaining full length-M provenance is unnecessary
in a general-field implementation; the binary reference uses bit masks.
Let gamma(H) be maximum row-circuit size (set gamma=1 if no circuits).
The existing primal-dual proof now gives gamma(H)-competitiveness,
with gamma(H)<=nu+1. These circuits are cocircuits of the column
matroid of D. There are at most M purchases; over T requests the
oracle runs at most M+T times, plus preprocessing and one representation
solve per request. For rational prices with denominators dividing Q,
the lcm of the input denominators, the dual increments and slacks
are nonnegative multiples of 1/Q and bounded by the prices. Hence
their bit lengths are polynomial in the price encoding size.

## Max-min slack selection

Among all currently inconsistent row circuits, maximize the minimum
remaining slack. Sort unpurchased rows by descending slack and run
one-pass elimination. The first inconsistency has the largest attainable
minimum slack: every earlier threshold prefix was consistent.
Ascending-slack deletion also attains that bottleneck (though it may
select another circuit): remove the least-slack row if inconsistency
persists; the first indispensable row identifies the best threshold.
Both retain the original gamma guarantee. Neither improves the
worst-case guarantee, even at nu=2 with positive integer weights.

### Tight family, no tie-breaking escape

Use binary vectors encoded as integers with XOR addition:

    D = (1,2,4,3,6)
    w = (4A-4,4A,4A+4,4A+1,6), integer A>=4
    requests = (3,5)

Column indices are zero-based. The dictionary is simple, rank 3,
nullity 2. For request 3 the minimal conflicts are {0,3},
{1,2,3}, {1,3,4}. Their initial bottlenecks are respectively
4A-4, 4A, 6. The unique maximizing conflict is {1,2,3}.
Raise its dual by 4A and purchase column 1 (the unique tight
coordinate). The only remaining conflict for request 3 is {0,3};
its bottleneck is 1, so purchase column 3 uniquely.
Now request 5. Its only conflict disjoint from the purchased
set {1,3} is {2,4}; their slacks are 4 and 6. Purchase column 2.
Every choice above is strict. Total cost = 12A+5.

Offline columns {3,4} have vectors 3 and 6, spanning 3 and 5.
They cost 4A+7. Any two-vector feasible set must be a basis of
span{3,5}={0,3,5,6}, so {3,4} is the sole feasible pair; any
three purchases cost at least 8A+2 > 4A+7. Therefore OPT=4A+7.

    ratio = (12A+5)/(4A+7) -> 3.

The universal nullity-two upper bound is exactly 3 for these
max-min-slack policies in the supremum sense. This is not a
lower bound for all online policies and does not settle the unit-cost
case. For comparison, lexicographic deletion has ratio 301/101 on
the earlier (1,2,4,3,5), (101,100,100,100,100), request 1 instance;
both max-min variants obtain 201/101 there. A local improvement
does not imply a stronger worst-case theorem.

## Binary nullity two has a graph representation

For a binary kernel matrix of rank two, partition the column indices
by row types 00, 10, 01, 11. When all three nonzero groups are present,
form three internally vertex-disjoint paths between two vertices,
with edges corresponding to the three groups. The graph's cycle
space consists of unions of two paths; it is exactly ker D after
the edge identification. If just two groups are present, form two
edge-disjoint cycles sharing a vertex. Attach the 00 edges as bridges.
Rank two guarantees at least two nonzero groups. Paths or cycles of
length one are allowed via multigraph parallel edges or loops.
The resulting incidence matrix has the same kernel as D, so the
individual column spans are linearly isomorphic via D a -> incidence a.

A general request maps to an even vertex subset T (a mod-2 incidence
vector), not necessarily a pair. It is feasible precisely when
each connected component of the purchased graph has even intersection
with T: necessity by sum of incidence coordinates, sufficiency by
pairing its vertices and selecting paths mod 2. Hence the full binary
nullity-two model is an online parity/T-join containment problem on
a theta graph or two cycles with bridges, not merely ordinary
single-pair Steiner tree. Whether this yields a sharper optimal
weighted or unit-cost online policy is open.

## Finite verification

Run python scripts/check_dual_cover_ge.py. The actual GF(2) oracle
computes a kernel basis by elimination, extracts conflicts with
provenance, and compares against independent exhaustive primal spans.
It checks minimality, dual feasibility, the certified competitive
bound and optimal max-min bottlenecks by exhaustive search. Costs
are exact Fractions, including rational profiles. It compares
lexicographic deletion, ascending-slack deletion and descending-slack
Gaussian elimination, records witnesses and verifies the parameterized
family for four A values. Tests do not prove the general theorem.
