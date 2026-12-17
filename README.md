# Algebraic Information Complexity

[🇺🇸 English](README.md) | [🇨🇳 中文说明](README.zh-CN.md)

**The same computation can require different amounts of information depending on which information representations are available.**

This research archive follows three concrete models, from structural constraints on bilinear algorithms to ideal-valued precision and irrevocable acquisition of linear queries.

## 1. Linear dependencies bound the cost of online acquisition

Let D be a known linear dictionary with M columns, rank r and nullity ν=M−r. A request is a vector in its span. Queries purchase dictionary columns permanently; linear combinations of purchased answers are free.

| Model | Competitive ratio or guarantee |
|---|---:|
| Arbitrary unit-cost linear queries | 1 |
| Independent dictionary | 1 |
| Single even circuit of size k, unit cost | 2−2/k |
| Any dictionary, positive additive costs, exact incremental Greedy | ≤ ν+1 |
| Direct sum of components with nullities νᵢ | ≤ 1+max νᵢ |

[Model and proofs](docs/ONLINE.md) · [Related work](docs/SOURCES.md)

## 2. Structural information changes required multiplication precision

In truncated polynomial multiplication over the reals, we analyzed n bilinear products under independent adversarial multiplicative perturbations and free exact linear operations. Under the uniform promise |aᵢbⱼ| ≤ ε^κ for truncated terms, the draft matched bounds yield total precision [n+n(n−1)(1−κ)/2]L+O(1), where ε=2⁻ᴸ. A separate three-coefficient analysis suggests a bottleneck under nonuniform promises.

[Precision proof draft](docs/PRECISION.md)

## 3. Representation restrictions change optimal encoding cost

For (Z/2ᴺZ)[z]/(zⁿ), let d=min(N,n). The ratio between optimal rectangular and arbitrary ideal-coset encoding costs can reach d. A target ideal (z−2) yields a ratio (d+1)/2 between coefficientwise and relational encodings. These are encoding comparisons, not measurements of acquisition or hardware costs.

[Finite-ring notes](docs/IDEALS.md)

## Methods and reproducibility

| File | Purpose |
|---|---|
| [docs/ONLINE.md](docs/ONLINE.md) | Definitions, online bounds and proofs |
| [docs/PRECISION.md](docs/PRECISION.md) | Bilinear constructions and proof audit |
| [docs/IDEALS.md](docs/IDEALS.md) | Finite rings, matching duality and encoding costs |
| [docs/SOURCES.md](docs/SOURCES.md) | Literature boundaries and open questions |
| [docs/ROADMAP.md](docs/ROADMAP.md) | Research agenda |

## Attribution

Xiwei Chen (SUNNY99) initiated and directed this AI-assisted exploration. The online analysis, algebraic derivations and verification planning were developed with GPT assistance; critical review excerpts supplied by the author informed the proof revisions. OpenAI's arithmetic tensor geometry motivated the exploration; the specific models here are distinct.

## Limitations

- This is a working research archive, not a peer-reviewed publication or a formal theorem-prover certificate.
- Proof drafts need independent review. Finite checks do not establish asymptotic results.
- The literature includes established precision, information complexity, functional compression, polynomial-function enumeration and online network design theories. Originality of the specific bounds remains under investigation.
- Greedy assumes access to exact minimum-support search; the bound concerns purchase cost, not polynomial-time computation.
- Encoding cost, access cost and arithmetic cost remain distinct. No hardware performance claim is made.
