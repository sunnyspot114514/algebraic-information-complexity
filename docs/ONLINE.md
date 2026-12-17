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
