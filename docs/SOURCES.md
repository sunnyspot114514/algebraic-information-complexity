# Sources and research boundary

These are checkpoints, not a comprehensive novelty review. The algebraic models and online acquisition bounds must not be conflated.

| Reference | Relevance |
|---|---|
| [OpenAI, Arithmetic Tensor Geometry, December 11 2026](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) | Motivation: multiple precision constraints and algebraic resource bounds. |
| [Minhao Liu, Precision Complexity of Algebraic Computation](https://arxiv.org/abs/2612.21447) | Direct comparison for multiplication-slot precision, border rank and the Box Model. The original two-tap result shares the Jordan-pencil structure; uniform-promise extension may be essentially a rescaling. |
| [Caruso, Roe, Vaccon, Tracking p-adic Precision](https://arxiv.org/abs/1402.7142) | Lattice-valued precision and correlation preservation already established. |
| Traub, Wasilkowski, Woźniakowski, Information-Based Complexity (1988); Plaskota, Noisy Information and Computational Complexity (1996) | Distinguish information acquisition, computation and precision. |
| [Giacobazzi, Ranzato, Scozzari, Making Abstract Interpretations Complete](https://www.sci.unich.it/~scozzari/paper/JACM00.pdf) | Representation expressiveness and abstract domain completeness. |
| [Bhargava p-orderings: overview](https://doi.org/10.4169/amer.math.monthly.124.9.773) | Classical polynomial-function count; our Newton basis calculation is a special case. |
| [Imase and Waxman, Dynamic Steiner Tree Problem](https://doi.org/10.1137/0404033) | Graphic dictionary reduction; classical logarithmic competitive lower bound. |
| [Alon et al., The Online Set Cover Problem](https://doi.org/10.1137/060661946) | Online irreversible acquisition, but coverage is not general linear spanning. |

The exact minimum-support problem Dα=v over F_2 is syndrome decoding (classical coding theory). Online matroid spanning, online subspace acquisition and online sparse representations remain priority searches for direct precedents. Our targeted searches did not establish absence of a prior theorem. No priority claim is made.

## Recent online-design comparison (checked 2026-12-19)

[Gholami, Hajiaghayi, Hajiaghayi and Jabbarzade, *The Tight Competitive Ratio of Greedy for Online Steiner Forest* (arXiv:2610.40569, 2026-10-29)](https://arxiv.org/abs/2610.40569) proves a tight Θ(log k log log k) ratio for irrevocable shortest-path Greedy on online Steiner Forest, versus Θ(log k) for the best online algorithm. This is a **nearby precedent for separating Greedy and minimax**. Its graphical pair-connectivity model does not establish our binary rank-five minimax values, nor is our vector-query purchase model equivalent to all online Steiner Forest instances. Avoid asserting a new online-model family until direct-prior-work checks are complete.

The rank-five experiment is a full finite enumeration up to coordinate symmetry for D=[I_5|u|v], with 325 unordered pairs of distinct nonbasis vectors. It is evidence about this finite class only.
