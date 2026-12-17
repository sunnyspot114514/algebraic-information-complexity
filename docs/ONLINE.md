# Online acquisition of linear information

## Model

Fix a field F, a publicly known finite column dictionary D in F^{n×M}, and positive fixed column costs w_j. The unknown input is x. An acquisition of column d_j returns <d_j,x>. Requests v_t in span(D) must be answered exactly for every possible x. Acquisition is irreversible; storage and linear arithmetic are free. A set S suffices exactly when v_t lies in span(D_S). This is a worst-case, value-independent model: the analysis optimizes sets, not input-dependent adaptive shortcuts.

The offline optimum is the minimum cost set spanning every requested vector. The online Greedy rule buys a minimum-cost extension enabling the current request. Exact search may be exponential.

## Nullity bound

Write ν=dim ker D. Let O be an offline optimal set, of cost OPT. At round t choose a representation α_t of v_t supported in O and a representation β_t supported in the purchased set S_t. Their difference c_t=β_t−α_t lies in ker D.

Call a round a deviation if a new column j outside O is purchased. Every newly purchased column has nonzero coefficient in a representation supported on S_t: otherwise its deletion would be feasible at strictly smaller cost. For each deviation choose one such new outside coordinate j_t. Then (c_t)_{j_t} ≠ 0, whereas for every earlier round u<t, (c_u)_{j_t}=0. The vectors c_t for deviation rounds are linearly independent, by considering the last pivot coordinate in any dependence. Hence at most ν deviation rounds occur.

Each deviation costs at most OPT, since purchasing the missing part of O is a feasible alternative. All other acquisitions belong to O and their cumulative cost is at most OPT. Therefore C_Greedy ≤ (ν+1) OPT. This argument holds for every tie-breaking rule and positive additive weights.

For unit costs Greedy never adds dependent columns, so C_Greedy ≤ rank D as well.

## Direct sum

For a direct sum of independent column spans D_i, project each request onto each component and run Greedy independently. Offline costs add; hence the bound becomes 1+max_i dim ker D_i. In fact the optimal deterministic competitive ratio on the direct sum is the maximum of those on its components (restrictions yield the lower bound and separate algorithms the upper bound).

## Single circuit

When nullity is one, the support C of a kernel generator is the only circuit. Outside C each representation is fixed. Set k=|C|; focus on unit costs. Let O_C be the offline choice in C, |O_C|=s. At the first deviation, a representation different from one supported in O_C must include every coordinate of C\O_C, by the unique kernel relation. Its added cost is ≥ k−s, whereas the offline representation needs ≤ s−|S∩C| acquisitions. Thus s≥ceil(k/2) if Greedy deviates. Greedy never purchases more than k−1 circuit elements. Its ratio is at most max(1,(k−1)/ceil(k/2)).

For even k=2h split C into two h-element sets. The circuit relation yields a common nonzero request with exactly these two supports of size h as its minimal choices (mixed nonzero scalars cannot produce a smaller support). An adversary then requests the individual columns in the other set. Offline cost h and every algorithm which chose one full set requires ≥2h−1 total by rank. An algorithm that buys extra columns is not helped by doing so: before the adversary chooses, it contains one entire set and its span plus the opposite set has rank 2h−1. Therefore optimal deterministic ratio is 2−2/k for even circuits. With an oblivious uniform choice of the two branches, Yao's principle gives 3/2−1/k; random choice of first representation matches this only on the two-branch request family.

## Graphic dictionary

For edges uv of an undirected graph use d_uv=e_u−e_v. A request e_v−e_r is spanned iff r and v are connected by purchased edges. Thus online Steiner tree embeds exactly; the classical logarithmic lower bound supplies unbounded ratios. See SOURCES.md. This is an existing problem in another notation, not a novelty claim.

## Open distinction

The bound on Greedy does not by itself establish the optimal deterministic (or randomized) ratio over all online algorithms. The exact worst-case function at nullity two and above remains open in this archive. Even a lower bound matching Greedy's upper bound would not establish a minimax lower bound.


## Sharpness of exact incremental Greedy (new, 2026-12-18)

For every fixed ν≥1, the factor ν+1 is the supremum of Greedy's ratio over unit-cost dictionaries with nullity ν when the field may grow. This is not a theorem about the best online algorithm.

A general construction uses a full-row-rank ν×s matrix V over a finite field, whose row span has minimum Hamming distance Δ≥2. Let v_1,...,v_ν denote its rows in a hub space F^s with standard basis O={e_1,...,e_s}. Set ℓ=Δ−1. Add ℓ−1 private independent auxiliary coordinates for each k. The kth alternative block A_k consists of its ℓ−1 auxiliary unit vectors and one final vector v_k minus their sum. Thus the block sum is v_k, each block has ℓ columns, and all dictionary columns together span ambient rank s+ν(ℓ−1). There are s+νℓ columns, so nullity is exactly ν.

All representations of a hub target u have the following form: every block A_k has a common coefficient λ_k (necessary for all private auxiliary coordinates to cancel), and the coefficients on O are u−Σ λ_k v_k. Conversely every choice of λ gives a representation.

Request v_1,...,v_ν first. Inductively Greedy has bought only the previous blocks. The new block A_k can serve v_k at cost ℓ. If a representation gives zero coefficient to A_k, its residual hub vector has nonzero coefficient of v_k in the row basis, and therefore has at least Δ nonzero hub entries. None are yet purchased. If it gives nonzero coefficient to A_k, it must buy the whole block. To attain cost precisely ℓ, it must buy no other new block or hub coordinate. Independence of the rows forces λ_k=1 and all other λ_j=0 when the hub residual vanishes. Therefore every exact Greedy implementation is forced to purchase precisely A_k, not just one particular tie-breaking rule.

Now request every e_j in the hub. The purchased blocks span a νℓ-dimensional space intersecting the hub exactly in span(v_1,...,v_ν), so Greedy needs s−ν further independent columns. It cannot purchase redundant columns, and each remaining available column belongs to O. Its final cost is νℓ+s−ν. Offline buys O for s; rank of the final requests proves OPT≥s. Hence the ratio is

1 + ν(Δ−2)/s.

### Growing field

Take prime q≥s, distinct α_1,...,α_s in F_q and rows v_k=(α_j^{k−1})_j for k=1,...,ν. A nonzero polynomial of degree ≤ν−1 has at most ν−1 roots, giving minimum distance Δ=s−ν+1 (the bound is attained by a product of ν−1 distinct linear factors). Thus ℓ=s−ν and

C_Greedy/OPT = (ν+1)(s−ν)/s → ν+1.

Combined with the upper bound, this proves tightness over growing fields. E.g. ν=2 and s=64 gives 186/64=2.90625.

### Fixed field, including binary

Take the columns of V to be all nonzero vectors in F_q^ν repeated t times. Then s=t(q^ν−1), rank ν, and every nonzero linear combination of rows has exactly Δ=t(q−1)q^{ν−1} nonzero entries. Therefore as t→∞ the Greedy ratio tends to

1 + ν (q−1)q^{ν−1}/(q^ν−1).

In particular over F_2 the ratio grows linearly in ν, with coefficient approaching 1/2. The fixed-field exact optimal Greedy factor is not determined by this construction.

### Verification and limitations

Run python scripts/check_greedy.py. It explicitly builds the dictionary, checks its rank and nullity, enumerates every kernel coset representation for each demand, verifies all first-stage minimum extensions are exactly the prescribed block, checks span feasibility by modular Gaussian elimination, and checks final costs. All 20 instances in the recorded run passed. This finite verification supports the implementation of the analytic construction, not general correctness or originality.

The online algorithm knows the entire dictionary. In particular, it could recognize and buy the hub O right at the first request in this example. On the displayed sequence that strategy pays exactly OPT, so the construction cannot be used as a lower bound on the best online policy. The mathematical question G(2) for those policies is still open in this archive.
