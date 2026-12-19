# Research roadmap · 2026-12-20

## A. Online linear acquisition (active)
- Preserve nullity upper bound, direct-sum reduction and single-circuit result.
- Greedy sharpness: solved asymptotically for growing fields; binary explicit lower family also verified. Optimal online policy remains a separate open question.
- Binary nullity-two exact minimax: rank 3/4 (61 dictionaries) and complete rank 5 (325 dictionaries reduced to 15 signatures). Observed maximum optimal ratio 5/3 at rank 5; not a general bound. Next: rank-6 optimized solver and nonbinary/weighted cases; distinguish best-tie Greedy from minimax.
- Check online matroid spanning and sparse-representation literature.
- General set-cover embedding: deterministic superlogarithmic lower bound established via classical source; complete primary randomized theorem audit and check incidence parameters. Do not pursue a universal deterministic O(log(nu+1)) upper bound.
- Single-pass dual-cover oracle: implemented and validated. Max-min slack weighted ratio 3 is tight already at nullity two, irrespective of tie-breaking on the witness. Do not treat slack ordering as a 2-competitive algorithm.
- Next: exploit binary nullity-two theta/two-cycle parity requests to design an algorithm with genuinely global state; exact weighted minimax and unit-cost gap remain open.

## B. Structural precision
- Independently audit n=3 nonuniform promise result.
- Try n=4 nonuniform promises and m=4 for n=3.
- Compare Liu §5 and §9 and clarify circuit versus bilinear formula model.

## C. Finite-ring representations
- Preserve exact encoding separation, matching dual and query lower bound.
- Avoid treating freely purchasable summaries as cheap observations.
- Study amortization only with an explicit cost and interface model.

Status: working notes; independent audit and systematic novelty review remain incomplete.
