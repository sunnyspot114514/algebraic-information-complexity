# General online set-cover embedding (2026-12-20)

## Theorem (unit costs, binary field)

Let a known set system have universe U of n elements, m nonempty sets F_l,
and union U. Put h_l=|F_l| and h=max h_l. For any common length k for
which a binary [k,h,delta] linear code exists, construct a simple linear
dictionary (if delta>=2) of M=mk columns, rank n+sum_l(k-h_l), and nullity

    nu = sum_l |F_l| - n <= mn.

Every exact online linear acquisition algorithm on this dictionary yields
an online set-cover policy with competitive ratio at most k/delta times
its own, including randomized policies against oblivious sequences.
The transfer is pointwise, not an average-case argument.

### Construction and proof

Use ambient V=F_2^U direct sum (direct sum_l P_l), with P_l a private
space of dimension k-h_l. For each l take an h_l-dimensional subcode C_l
of the common code (a subspace retains the distance lower bound).
Choose an isomorphism A_l:F_2^k -> span{e_u:u in F_l} direct sum P_l
taking C_l onto the first summand; extend any code basis to a basis.
The l-th block consists of A_l's images of the k coordinate vectors.
All blocks span V, so the displayed rank and nullity are exact.
Within each block its columns are independent. If delta>=2 no column is
in the shared summand (its preimage would be a weight-one codeword);
therefore distinct blocks cannot have identical columns.

For any set of purchased columns S, call l active if |S intersect block_l|
>= delta. To answer e_u, every block's private contribution must vanish,
so every nonzero block coefficient vector belongs to C_l and requires
at least delta purchased columns. Only blocks containing u can contribute
the u-coordinate. Consequently the active sets cover all answered
element requests. Whenever the simulated online linear algorithm activates
a block, purchase its set in the set-cover policy. This never reverses
a purchase, requires no knowledge of future requests, and is valid for
each realization of its random bits.

Writing SC for the induced set-cover policy and LIN for the given
algorithm, on every request sequence,

    delta * cost_SC <= cost_LIN,
    delta * OPT_SC <= OPT_LIN <= k * OPT_SC.

The first inequality counts disjoint blocks; the offline lower inequality
uses the same activation argument; the upper inequality purchases full
blocks of any offline cover. Thus cost_SC/OPT_SC <= (k/delta) *
cost_LIN/OPT_LIN. The inequality persists in expectation for fixed
sequences and implies the stated transfer of lower bounds.

The simplex code provides k=2^h-1 and delta=2^(h-1), with relative
distance above 1/2. Polynomial-size existence is also sufficient: choose
a random h x k binary generator with k=16h. For each nonzero message its
encoded bits are independent uniform bits. By the binomial entropy bound,
the probability of weight <= k/4 is at most 2^(-k(1-H_2(1/4))).
Union bound over fewer than 2^h messages is strictly below one. A
generator avoiding these failures is injective with delta>k/4.
This is an existence argument, not a deterministic polynomial-time
construction claim. Full dictionary description then has polynomial size
in the set-system description (removing unused elements). The same proof
allows weighted sets by pricing every column in a block at its set cost.

## Consequences and limits

Alon, Awerbuch, Azar, Buchbinder and Naor, *The Online Set Cover Problem*
(2009; [author PDF, section 5](https://www.cs.tau.ac.il/~afek/online_set_cover.pdf)),
give an unweighted deterministic lower bound of order
(log m log n)/(log log m+log log n) in a range including m=n for large n.
Taking such balanced instances and nu<=n^2 proves, along an unbounded
family of simple binary unit-cost dictionaries, a deterministic lower
bound Omega((log(nu+1))^2/log log(nu+2)). Here we need only the one-way
parameter inequality, not an assertion that nu=Theta(n^2).
Unbounded nullity follows from the nu+1 upper bound and the diverging
set-cover lower bound. This disproves a universal deterministic O(log(nu+1))
upper bound. It is a corollary of the transfer and a classical theorem,
not a new set-cover lower bound.

Randomized status: Levin ([arXiv:2609.20610](https://arxiv.org/abs/2609.20610))
reports a randomized lower bound of the same order in the range
log^2 n <= m <= 2^n. If its balanced unit-cost oblivious-adversary theorem
is confirmed, the identical superlogarithmic corollary follows.
The retrieved abstract and secondary record were not a complete primary
proof audit; this stronger randomized corollary is deliberately conditional.
Doron-Arad and Naor ([arXiv:2609.12183](https://arxiv.org/abs/2609.12183))
report an Omega(sqrt(m)) unweighted randomized bound in terms of the
number of sets. A bound in m alone cannot be directly converted to a
power of nu without the hard-instance universe/incidence scaling.
The earlier self-contained randomized logarithmic lower bound remains
unconditional within our proof model.

## Verification

Run python scripts/check_set_cover_embedding.py. Four explicit small
simplex-subcode set systems were checked over every purchase subset and
every task subset, including unequal set sizes, overlap and full rank.
This verifies the activation implication and both OPT inequalities for
these finite cases, not the general lower-bound sources.
