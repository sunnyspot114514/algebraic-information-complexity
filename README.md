# Algebraic Information Complexity

[🇺🇸 English](README.md) | [🇨🇳 中文说明](README.zh-CN.md)

**The same computation can require different amounts of information depending on which information representations are available.**

This research archive follows three concrete models, from structural constraints on bilinear algorithms to ideal-valued precision and irrevocable acquisition of linear queries.

## 1. Linear dependencies bound the cost of online acquisition

Let D be a known linear dictionary with M columns, rank r and nullity ν=M−r. A request is a vector in its span. Queries purchase dictionary columns permanently; linear combinations of purchased answers are free.

**The ν+1 bound for exact incremental Greedy is asymptotically tight when the field may grow.** A separate binary construction also attains a ratio growing linearly with ν. The code checked all minimum-cost representations for 20 finite dictionaries (including the first-stage unique minimum acquisition).

| Model | Competitive ratio or guarantee |
|---|---:|
| Arbitrary unit-cost linear queries | 1 |
| Independent dictionary | 1 |
| Single even circuit of size k, unit cost | 2−2/k |
| Any dictionary, positive additive costs, exact incremental Greedy | ≤ ν+1 |
| Growing-field Greedy worst case, fixed ν | supremum ν+1 |
| Direct sum of components with nullities νᵢ | ≤ 1+max νᵢ |

[Model and proofs](docs/ONLINE.md) · [Recorded output](results/greedy.txt) · [Related work](docs/SOURCES.md)

| Nullity ν | Hub dimension s | Greedy | Offline | Ratio |
|---:|---:|---:|---:|---:|
| 1 | 64 | 126 | 64 | 1.969 |
| 2 | 16 | 42 | 16 | 2.625 |
| 2 | 64 | 186 | 64 | **2.906** |
| 3 | 16 | 52 | 16 | 3.250 |

These are exact constructed-instance purchase counts, not benchmark-dependent runtime or a lower bound on the best online algorithm.

### Exact minimax pilot

**Exact minimax expansion (2026-12-19).** Ranks 3–4: 61 labeled binary dictionaries; rank 5: all **325 labeled dictionaries**, reduced to 15 coordinate-symmetry patterns. The maximum optimal deterministic ratio rises from 3/2 to **5/3**. Optimal tie-breaking Greedy matches minimax in each tested case, but this does not prove global equality. [Method and scope](docs/MINIMAX.md) · [Rank-5 CSV](results/minimax_rank5.csv).

### Basis strategies and randomized lower bounds

Exact deterministic circuit ratio: max(1,(k−1)/ceil(k/2)). A multi-branch construction gives randomized online lower bound 2−1/(ν+1) in the supremum sense; nine restricted-game enumerations agree. [Proofs](docs/BASIS_STRATEGIES.md) · [Results](results/multibranch.csv).

### Hierarchical lower bounds

A binary simplex-code and tree construction gives Ω(log(ν+1)) lower bounds for all deterministic and randomized online policies. [Proof](docs/HIERARCHICAL.md) · [Finite checks](results/hierarchical.csv) (code-distance checks, not full minimax experiments).

### Dual-cover algorithm

Minimal inconsistent linear constraints and online primal-dual covering yield a polynomial-time (ν+1)-competitive algorithm without exact minimum-support search. [Proof](docs/DUAL_COVER.md) · [Checks](results/dual_cover.txt).

### General set-cover transfer and slack counterexample (2026-12-20)

The binary code embedding extends from trees to arbitrary set systems, with nullity equal to incidence count minus universe size. It transfers the classical deterministic set-cover lower bound to **Ω(log²(ν+1)/log log(ν+2))** along an unbounded family of unit-cost dictionaries. The analogous stronger randomized transfer is conditional on a full source audit. [Proof](docs/SET_COVER_EMBEDDING.md) · [Checks](results/set_cover_embedding.txt).

A one-pass Gaussian-elimination oracle extracts a minimal inconsistent row circuit. Max-min remaining slack improves some instances but **still has worst-case ratio 3 at nullity two with weighted costs**, even with unique choices: (12A+5)/(4A+7) → 3. [Proof and graph characterization](docs/DUAL_COVER_GE.md) · [12,790 test instances and tight-family checks](results/dual_cover_ge.txt).

### Historical signature oracle

Compress historical demands to a span basis. Binary nullity two admits an exact quadratic-size signature-pair oracle; general nullity admits an XP algorithm. Cross-checked against exhaustive purchase subsets on 11343 instances. [Proof](docs/SIGNATURE_ORACLE.md) · [Results](results/signature_oracle.json)

### Parameterized hardness

Multicolored Clique reduces to exact offline historical acquisition parameterized by nullity, proving W[1]-hardness even for simple binary unit-cost dictionaries. [Proof](docs/PARAMETERIZED_HARDNESS.md) · [Checks](results/clique_gadget.txt)

### Parameter boundaries

Exact FPT algorithms for joint parameters (ν,d) (historical rank) and (ν,b) (positive integer purchase budget) over fixed fields; single-request acquisition is FPT in ν. Online Greedy also satisfies min(d,ν+1). [Proofs and conditional ETH transfer](docs/PARAMETER_BOUNDARIES.md) · [Checks](results/parameter_boundaries.txt)

## 2. Structural information changes required multiplication precision

In truncated polynomial multiplication over the reals, we analyzed n bilinear products under independent adversarial multiplicative perturbations and free exact linear operations. Under the uniform promise |aᵢbⱼ| ≤ ε^κ for truncated terms, the draft matched bounds yield total precision [n+n(n−1)(1−κ)/2]L+O(1), where ε=2⁻ᴸ. A separate three-coefficient analysis suggests a bottleneck under nonuniform promises.

[Precision proof draft](docs/PRECISION.md)

## 3. Representation restrictions change optimal encoding cost

For (Z/2ᴺZ)[z]/(zⁿ), let d=min(N,n). The ratio between optimal rectangular and arbitrary ideal-coset encoding costs can reach d. A target ideal (z−2) yields a ratio (d+1)/2 between coefficientwise and relational encodings. These are encoding comparisons, not measurements of acquisition or hardware costs.

[Finite-ring notes](docs/IDEALS.md)

## Methods and reproducibility

Python 3.10+; standard library only. Run from the root:

```bash
python scripts/check_greedy.py
python scripts/check_ideals.py
python scripts/check_minimax.py
python scripts/check_multibranch.py
python scripts/check_hierarchical.py
python scripts/check_dual_cover.py
python scripts/check_dual_cover_ge.py
python scripts/check_set_cover_embedding.py
python scripts/check_signature_oracle.py
python scripts/check_clique_gadget.py
python scripts/check_parameter_boundaries.py
python scripts/check_minimax_rank5.py
```

The first script checks 20 constructed dictionaries by exhaustive kernel-coset enumeration and modular rank; the second checks 96 target profiles against assignment duality and six evaluation quotient rings. [Greedy log](results/greedy.txt) · [Finite-ring log](results/ideals.txt)

| File | Purpose |
|---|---|
| [docs/ONLINE.md](docs/ONLINE.md) | Definitions, online bounds and proofs |
| [docs/PRECISION.md](docs/PRECISION.md) | Bilinear constructions and proof audit |
| [docs/IDEALS.md](docs/IDEALS.md) | Finite rings, matching duality and encoding costs |
| [docs/SOURCES.md](docs/SOURCES.md) | Literature boundaries and open questions |
| [docs/ROADMAP.md](docs/ROADMAP.md) | Research agenda |

## Research context

Inspired by OpenAI's arithmetic tensor geometry, this exploration asks how information representations and acquisition constraints affect computational cost. See [related work](docs/SOURCES.md) for connections to information-based complexity, precision tracking and coding theory.

## Limitations

- This is a working research archive, not a peer-reviewed publication or a formal theorem-prover certificate.
- Proof drafts need independent review. Finite checks do not establish asymptotic results.
- The literature includes established precision, information complexity, functional compression, polynomial-function enumeration and online network design theories. Originality of the specific bounds remains under investigation.
- Greedy assumes access to exact minimum-support search; the bound concerns purchase cost, not polynomial-time computation.
- Encoding cost, access cost and arithmetic cost remain distinct. No hardware performance claim is made.
