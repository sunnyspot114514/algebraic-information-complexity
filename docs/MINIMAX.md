# Exact binary online minimax pilot

State (S,W): purchased columns S and span W of all demands. Stop payoff is |S|/OPT(W), where OPT(W) is the smallest dictionary subset spanning W. The adversary chooses a vector outside W; the algorithm chooses a feasible superset of S. Maximize over stop or demand, minimize over responses. Every transition increases dim W, so recursion terminates. Demands already in W can be ignored: they convey no new constraints, and speculative purchases can be deferred until a demand requires them. For Greedy, restrict responses to minimum incremental cardinality; ties are optimized by the minimax policy. This is not worst tie-breaking Greedy.

Enumerate a standard basis plus two distinct nonzero nonbasis columns over F2. Every simple binary dictionary of nullity two can be put in this form after choosing a basis and relabeling, but the counts are labeled pairs, not isomorphism classes. Rank 3: 6 pairs, all ratio 3/2. Rank 4: 55 pairs, 3 ratio 1 and 52 ratio 3/2. Optimal policy and best-tie Greedy agree on these 61 instances. No general bound follows from this finite pilot. Run python scripts/check_minimax.py.


## Complete rank-five binary classification (2026-12-19)

Let D=[I_5|u|v], where u and v are distinct, nonzero, nonbasis vectors in F_2^5. There are C(26,2)=325 unordered pairs. A permutation of the five basis coordinates and an exchange of u and v preserve both the online minimax value and the minimum-increment Greedy minimax value.

Classify each pair by a=|supp(u)\\supp(v)|, b=|supp(v)\\supp(u)|, c=|supp(u)∩supp(v)|, z=5-a-b-c; impose a<=b. Exactly **15** signatures occur, covering all 325 pairs with their multiplicities. The solver evaluates one canonical representative of every signature using exact rational payoffs and verifies the complete frequency histogram. This is a complete enumeration up to the stated symmetries for this restricted class, not a classification of all binary rank-five dictionaries with dependent/repeated columns.

| Optimal deterministic ratio | Number of labeled dictionaries |
|---|---:|
| 1 | 15 |
| 3/2 | 275 |
| 5/3 | 35 |
| **Total** | **325** |

The best-tie-breaking Greedy minimax value agrees with the unrestricted minimax value for all 15 signatures. Consequently the examples establish the exact finite lower bound G_{F2}(2)>=5/3, but not any matching general upper bound. A preliminary attempt at rank-six exact minimax exceeded the execution limit and is excluded from the table.

Reproduce with `python scripts/check_minimax_rank5.py`, using the existing `scripts/check_minimax.py` as its solver. The exact output is recorded at [results/minimax_rank5.csv](../results/minimax_rank5.csv). The file's last lines assert that all signatures and multiplicities are covered.

**Scope check:** The recurrence permits an online algorithm to buy any superset after each newly independent demand, including anticipatory purchases, and the adversary may stop after any request. Demands already in the acquired task span do not impose new information requirements; under persistent observations, delaying a purely anticipatory purchase until the next genuinely new demand does not raise its cost. Best-tie Greedy restricts the *current* purchase to a minimum-cost extension, but chooses its ties strategically using the whole game. It is not arbitrary-tie Greedy.
