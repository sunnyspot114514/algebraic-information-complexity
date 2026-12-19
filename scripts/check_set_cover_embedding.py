"""Explicit simplex-subcode embedding, with exhaustive small-instance checks."""
from itertools import combinations
from check_dual_cover_ge import dictionary_system, indices, reduce, spans


def embed(n, family):
    assert set().union(*map(set, family)) == set(range(n))
    h = max(map(len, family))
    k = (1 << h) - 1
    delta = 1 << (h - 1)
    D, next_private = [], n
    for F in family:
        basis = [sum(((j >> i) & 1) << (j - 1) for j in range(1, k + 1))
                 for i in range(len(F))]
        coordinates = [1 << u for u in F]
        pivots = {}
        for j, row in enumerate(basis):
            x, w = reduce(row, 1 << j, pivots)
            assert x
            pivots[x.bit_length() - 1] = x, w
        for j in range(k):
            x, w = reduce(1 << j, 1 << len(coordinates), pivots)
            if x:
                pivots[x.bit_length() - 1] = x, w
                coordinates.append(1 << next_private)
                next_private += 1
        assert len(coordinates) == k
        for j in range(k):
            x, w = reduce(1 << j, 0, pivots)
            assert not x
            D.append(sum(coordinates[i] for i in indices(w)))
    return tuple(D), k, delta


def check(n, family):
    D, k, delta = embed(n, family)
    assert len(set(D)) == len(D) and 0 not in D
    _, _, nu = dictionary_system(D)
    assert nu == sum(map(len, family)) - n
    span = spans(D)
    have = [sum(1 << u for u in range(n) if 1 << u in s) for s in span]
    opt_lin = [len(D)+1] * (1 << n)
    opt_sc = [len(family)+1] * (1 << n)
    for p, tasks in enumerate(have):
        active = set().union(*(set(F) for i,F in enumerate(family)
                              if ((p >> (i*k)) & ((1 << k)-1)).bit_count() >= delta))
        assert all(u in active for u in indices(tasks))
        sub = tasks
        while True:
            opt_lin[sub] = min(opt_lin[sub], p.bit_count())
            if not sub: break
            sub = (sub-1)&tasks
    for m in range(1 << len(family)):
        covered = set().union(*(set(family[i]) for i in indices(m)))
        tasks = sum(1 << u for u in covered)
        sub = tasks
        while True:
            opt_sc[sub] = min(opt_sc[sub], m.bit_count())
            if not sub: break
            sub = (sub-1)&tasks
    assert all(delta*b <= a <= k*b for a,b in zip(opt_lin,opt_sc))
    print(f"PASS U={n} F={family} k={k} delta={delta} nu={nu} "
          f"purchase subsets={len(span)} opt_linear={opt_lin} opt_cover={opt_sc}")


if __name__ == "__main__":
    for r in range(2,4):
        family = tuple(combinations(range(3),2))[:r]
        check(3, family)
    check(3, ((0,), (1,2), (0,2)))
    check(4, ((0,1,2), (1,2,3)))
