# Basis strategies and multi-branch lower bounds

## Static basis strategies
For a basis B let L_B(d_j) be the total cost of its unique expansion support. The exact competitive ratio of the lazy fixed-basis policy is max_j L_B(d_j)/w_j: the upper bound follows by expanding every offline column, and the lower bound by requesting a maximizing column (OPT <= w_j). The randomized fixed-basis optimum against oblivious sequences is min_p max_j E_p L_B(d_j)/w_j by the same argument. This is a finite LP. For graphic dictionaries the quantity is maximum weighted tree stretch.

For a unit-cost circuit of k columns, uniform deletion gives exact randomized fixed-basis ratio 2-2/k. For positive weights with W=sum w_j and all w_j<W/2, the optimum is 1+1/sum_j[w_j/(W-2w_j)], by equalizing deletion risks. If some w_j>=W/2, deleting it gives ratio 1. These are analytic results; no new LP run is claimed here.

## Exact deterministic circuit ratio
For k>=2, the ratio is max(1,(k-1)/ceil(k/2)). The previous Greedy upper bound applies. Split the circuit into floor(k/2) and ceil(k/2) columns. The unique relation supplies a nonzero request with two disjoint representations. Any feasible purchased set contains one full side (any other representation uses all columns). Request all columns on the opposite side; the union spans rank k-1 and offline cost is at most ceil(k/2). This proves the lower bound, including odd k. Thus for odd k dynamic deterministic Greedy strictly beats optimal randomized fixed bases.

## Multi-branch randomized lower bound
Let m>=2, k>=2. In a space with independent vectors v and u_{ij} (i=1..m,j=1..k-1), define block A_i consisting of the k-1 private unit vectors u_{ij} and v-sum_j u_{ij}. Each block sums to v. The dictionary has mk columns and rank 1+m(k-1), hence nullity m-1, over any field. A representation of v must have constant coefficients within each block, with their sum equal to 1. Therefore the first request v forces purchase of at least one complete block A_i.

Choose a branch J uniformly before the algorithm starts; after v request every column of A_J. Offline cost exactly k by rank. For any deterministic policy, fix one complete initial block A_i. If J=i the cost is at least k; otherwise the union A_i and A_J has rank 2k-1, so cost is at least 2k-1. Expected ratio is at least 1+(m-1)(k-1)/(mk). Yao's principle gives this lower bound for randomized algorithms against oblivious adversaries. Uniformly choosing the first block and buying only necessary additional columns achieves it on this restricted sequence family. This does not establish the ratio on unrestricted requests. As k grows, the bound tends to 2-1/m=2-1/(nu+1). For nu=2 it tends to 5/3. The deterministic lower bound tends to 2, by selecting a different branch. These are independent derivations, not novelty claims.

## Verification
Exhaustively enumerate all initial purchased subsets containing a full block for m,k in {2,3,4}. The rank of a union U is |U|-max(0,b(U)-1), where b counts complete blocks; kernel vectors are constant on blocks and sum to zero. The expected rank lower bound minimized over initial subsets matches the formula in all nine cases. This checks the restricted game, not the unrestricted minimax problem. Run python scripts/check_multibranch.py.
