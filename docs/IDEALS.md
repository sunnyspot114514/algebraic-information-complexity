# Information representations in finite filtered rings

R=(Z/2^N Z)[z]/(z^n). Represent input uncertainty as cosets x+I. Price one fixed-length coset code by B(I)=log_2 |R/I|. An ideal is a representation of uncertainty, not a free measurement oracle.

## Error propagation

The smallest ideal containing every product error of independent x+I,y+J is H=xJ+yI+IJ: choose either perturbation zero to isolate linear terms, subtract them to isolate pairwise products. Thus product is fixed modulo K iff H⊆K. The actual error set need not equal H.

Rectangular ideals 2^az^b R multiply by adding both indices (zero when a≥N or b≥n). Their sum need not be rectangular. A monomial ideal has canonical decreasing profile N≥e_0≥...≥e_{n−1}≥0 and generators 2^{e_i}z^i; cost Σe_i. Sum is componentwise min, product is truncated min-plus convolution. These are classical algebraic facts.

## Zero-center target

For target monomial profile g, optimize Σ(e_i+f_i) subject to e_i+f_j≥g_{i+j} for i+j<n. Extend edge weights w_ij=g_{i+j} on that triangle, zero elsewhere. The dual is maximum-weight bipartite assignment, by integral LP duality. Potentials can be taken nonnegative, integer and clipped at N. Replace each profile by its prefix minima without breaking constraints: w is nonincreasing in each index. This proves exact matching formula. For zero target (g_i=N), the anti-diagonal matching gives nN and constant profiles e=a,f=N−a attain it.

## Encoding separations

For unit centers x=y=1, precision modulo K iff I,J⊆K. Arbitrary ideal optimum is 2B(K); monomial optimum is 2B(M(K)), where M(K) is the largest monomial subideal. Restricting to rectangular ideals is analogous.

For K=(2,z), general and monomial cost 2; rectangular cost 2min(N,n), attained by buying all coefficient parity bits or exact constant coefficient.

For d=min(N,n), K=(z−2), quotient is Z/2^d Z via evaluation at 2. General cost 2d; monomial exponent profile is max(d−i,0), cost d(d+1); ratio (d+1)/2. Under direct independent bit queries computing evaluation at 2 requires every relevant bit (flip any unqueried relevant bit to change output), namely d(d+1)/2 bits per input. Hence coding savings are not acquisition savings.

For every proper ideal I write D=B(I). R/I is local of composition length D with simple factor F_2, so its maximal ideal has Dth power zero. Therefore (2,z)^D⊆I. In particular an admissible rectangular subideal of I costs at most min(N,n)D (take either 2^D R or z^D R). Replacing the optimal arbitrary ideals by such subideals preserves feasibility. Together with the (2,z) construction, the worst rectangular/general ratio is exactly min(N,n) including over arbitrary input centers and target ideals. The monomial/general worst ratio Γ equals max_{I proper} B(M(I))/B(I) by replacing each optimum ideal by M(I) and realizing each ratio with unit centers. Bounds (d+1)/2≤Γ≤d. A tighter bound is max_{1≤D≤Nn} Σ_i min(N,max(D−i,0))/D; for N=n=s this is ≤(2−sqrt 2)s+O(1). Exact Γ remains open here.

## Multiple tasks and classical polynomial functions

For tasks requesting coset codes modulo I_i, joint information cost is B(∩I_i); for two, overlap is B(I+J), by cardinality of sums/intersections. For uniform inputs the cost is entropy, hence submodular. This is not the same as submodularity of computational task value.

For d≤min(N,n), m≤n, evaluating f at 0,2,...,2(m−1) modulo 2^d yields image log-size Σ_{k<m} max(d−k−v_2(k!),0). Newton basis ∏_{i<k}(z−2i) gives a triangular binomial matrix times diagonal 2^k k!, and basis polynomials of degree ≥m vanish at these m points. This is a special case of Bhargava p-orderings; not claimed as original.
