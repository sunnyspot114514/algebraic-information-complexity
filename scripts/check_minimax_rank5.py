"""Full rank-five binary nullity-two classification, reduced by symmetry.

Run from repository root: python scripts/check_minimax_rank5.py
Requires only standard library and scripts/check_minimax.py.
"""
from collections import Counter
from itertools import combinations
from check_minimax import solve


def canonical_signature(u, v, rank):
    a = (u & ~v).bit_count()
    b = (v & ~u).bit_count()
    c = (u & v).bit_count()
    z = rank - (u | v).bit_count()
    return min(a, b), max(a, b), c, z


def main():
    rank = 5
    basis = tuple(1 << i for i in range(rank))
    nonbasis = [u for u in range(1, 1 << rank) if u not in basis]
    frequencies = Counter(canonical_signature(u, v, rank)
                          for u, v in combinations(nonbasis, 2))
    assert sum(frequencies.values()) == 325
    assert len(frequencies) == 15
    print('a,b,c,zero,labelled_pairs,opt_ratio,best_tie_greedy_ratio', flush=True)
    optimal_hist = Counter()
    for (a, b, c, z), multiplicity in sorted(frequencies.items()):
        u = ((1 << a) - 1) | (((1 << c) - 1) << (a + b))
        v = (((1 << b) - 1) << a) | (((1 << c) - 1) << (a + b))
        optimal, greedy = solve(basis + (u, v))
        assert optimal == greedy
        optimal_hist[str(optimal)] += multiplicity
        print(f'{a},{b},{c},{z},{multiplicity},{optimal},{greedy}', flush=True)
    assert optimal_hist == Counter({'3/2': 275, '5/3': 35, '1': 15})
    print('total_patterns=15,covered_labelled_pairs=325')
    print('labelled_histogram=' + repr(dict(optimal_hist)))
    print('PASS: complete rank-five classification, exact rational minimax')


if __name__ == '__main__':
    main()
