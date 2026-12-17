# Structured-domain precision complexity (proof draft)

Model: ε=2^(-L), fixed n, bilinear formulas with exactly n rank-one products; exact free linear maps, independent adversarial relative perturbations at each product. Inputs satisfy |a_i|,|b_j|≤1 and |a_i b_j|≤h=ε^κ for i+j≥n. Output is c_k=Σ_{i+j=k} a_i b_j, k<n. Output norm is maximum absolute coefficient error. Constants may depend on fixed n. This is not a lower bound on arbitrary circuits, and it does not charge the acquisition of the promise.

## Uniform structural constraint

Real upper bound: interpolate the product at n distinct symmetric real nodes t ξ_r with fixed ξ_r. The monic node polynomial has coefficient of z^{n−1} zero, and coefficient of z^{n−2} of order t². For degrees j≥n, the remainders of z^j modulo this polynomial have each coefficient O_n(t²), by scaling the variable and symmetry for j=n (the z^{n−1} coefficient vanishes). Thus total deterministic bias O_n(ht²); inverse Vandermonde gives perturbation O_n(max_r 2^{-b_r} t^{-(n−1)}). Take t=Θ_n((ε/h)^{1/2}) with a sufficiently small prefactor, and add O_n(1) guard bits. Per-product rate is 1+(n−1)(1−κ)/2.

Lower bound: write S_k(i,j)=1[i+j=k]. Let B=S_{n−1} (reversal matrix), A=S_{n−2} and J=AB^{-1} (upper Jordan block). Zero-product perturbations give componentwise coefficient deviations O(ε) on i+j<n, O(ε/h) otherwise, by testing standard basis pairs or one scaled basis vector. Set δ=ε/h. For κ<1 and δ small, approximate B̃ is invertible. A rank-n expression B̃=U diag(w_r) V^T forces U,V invertible and each w_r nonzero; hence J̃=ÃB̃^{-1} is similar over R to a real diagonal matrix. J̃=J+O_n(δ), trace(J̃²)=O_n(δ), so every real eigenvalue is O_n(sqrt δ). Cyclicity persists in a neighborhood of J (a fixed cyclic-vector determinant is nonzero), so all eigenvalues are distinct.

For term r in B̃, B_r=P_r B̃ with spectral projector P_r=∏_{s≠r}(J̃−λ_s I)/∏_{s≠r}(λ_r−λ_s). The numerator times B̃ tends to J^{n−1}B=E_{00}; its (0,0) entry is bounded away from zero for δ sufficiently small. The denominator is O_n(δ^{(n−1)/2}). Thus |(B_r)_{00}|≥c_n δ^{−(n−1)/2}. Test a=b=e_0 and compare ±2^{−b_r} perturbations of just product r; their difference removes deterministic bias. Required error ε forces
b_r≥[1+(n−1)(1−κ)/2]L−O_n(1).

The small-δ threshold requires (1−κ)L≥C_n. Both bounds apply per product even for heterogeneous precision. Total cost is [n+n(n−1)(1−κ)/2]L+O_n(1).

Endpoint κ=1: B̃B is lower triangular up to O(ε) above diagonal, with diagonal 1+O(ε) and bounded entries below it. Its inverse has the same structure. Therefore (B̃^{-1})_{ji}=O(ε) for i+j≥n and O(1) otherwise. Since B̃ is an invertible sum of n rank-one B_r, trace(B̃^{-1}B_r)=1. Paired perturbation tests bound (B_r)_{ij} by ε2^{b_r} below degree n and by 2^{b_r} otherwise. Taking the trace forces 1≤O_n(ε2^{b_r}), hence b_r≥L−O_n(1). The upper construction uses constant t small enough.

Complex variant: nodes t times nth roots of unity, remainder via z^n=t^n, give bias O(ht^n). Eigenvalues of the perturbed Jordan block all satisfy O_n(δ^{1/n}) by bounding coefficients of the characteristic polynomial and its roots. The same projector argument therefore gives the matching rate 1+(n−1)(1−κ)/n. A complex multiply counts as one complex product, not one real multiply.

The lower bound only needs the last two output slices. Uniform rescaling may account for these results; compare Liu 2026 before any novelty claim.

## Nonuniform n=3 candidate

Promises exponents p,q,r for a_1 b_2, a_2 b_1, a_2 b_2. Set δ_p=ε^{1−p}, δ_q=ε^{1−q}, δ_r=ε^{1−r}. Approximate slices (remainder O(ε) entrywise) are:
B=[[0,0,1],[0,1,u],[1,v,w]],
A=[[0,1,0],[1,0,a],[0,b,c]],
C=[[1,0,0],[0,0,d],[0,e,f]],
where u,a,d=O(δ_p); v,b,e=O(δ_q); w,c,f=O(δ_r).

B has determinant −1, so inversion is uniformly bounded under O(ε) perturbation. X=A B^{-1}, Y=C B^{-1} commute for a shared rank-three decomposition. Exact expressions for the displayed matrices:
X=[[-u,1,0],[a+uv−w,−v,1],[c−bu,b,0]];
Y=[[uv−w,−v,1],[d,0,0],[f−eu,e,0]].
From [X,Y] obtain v−u=O(ε), w−b−v²=O(ε), a+uv−w=O(ε).
Consequently trace X²=2w+O(ε), and w=O(min δ_p,δ_q,δ_r). Using the remaining commutator entries gives c=O(min δ_p,δ_q,δ_r) when the minimum tends to zero: d−c+bu+v(a+uv−w)=O(ε), c−bu−e=O(ε), and d/e are respectively O(δ_p/δ_q); if δ_r is smallest this follows directly. For μ=min(p,q,r)<1 the reality of the eigenvalues and trace X²→0 imply trace X=−u−v+O(ε)→0; with u=v+O(ε), both tend to zero even if only δ_r is small. Then a,b,w,c→0, X→J and B→S_2. Apply the real projector proof to obtain b_i≥(2−μ)L−O(1). Uniform-promise interpolation supplies upper bound. The all-ones endpoint follows above.

Candidate total cost (6−3μ)L+O(1), so any proper subset of equally strong constraints saves no leading-order bits. The exact scope (all real rank-three bilinear formulas, no affine terms) and proof need independent checking. A future direction is n=4, partial promises, and intermediate budgets n<m<2n−1.

## Prior errors corrected

The earlier one-sided two-product construction gave a suboptimal slope: symmetric ±t evaluation has second-order bias, not first-order. The proof of the uniform model must not assume entrywise convergence at κ=1. Nonuniform bounds must use simultaneous diagonalization, not independent slice perturbations. Nothing here proves novelty or a general input-acquisition/internal-precision joint optimum.
