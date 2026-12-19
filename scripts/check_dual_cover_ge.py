"""Actual GF(2) conflict oracle + independently exhaustive span checks."""
from fractions import Fraction
from itertools import combinations, product
from random import Random


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def reduce(v, witness, pivots):
    while v:
        p = v.bit_length() - 1
        if p not in pivots:
            break
        x, y = pivots[p]
        v ^= x
        witness ^= y
    return v, witness


def dictionary_system(D):
    """Column elimination gives a representation oracle and a kernel basis."""
    pivots, kernel = {}, []
    for j, col in enumerate(D):
        x, w = reduce(col, 1 << j, pivots)
        if x:
            pivots[x.bit_length() - 1] = x, w
        else:
            kernel.append(w)
    H = tuple(sum(((k >> j) & 1) << i for i, k in enumerate(kernel))
              for j in range(len(D)))
    return pivots, H, len(kernel)


def conflict(H, a, order):
    """One elimination pass; return a minimal inconsistent row support."""
    pivots = {}
    for j in order:
        # provenance of each reduced row, including its original RHS parity
        x, w = reduce(H[j], 1 << j, pivots)
        if x:
            pivots[x.bit_length() - 1] = x, w
        elif (w & a).bit_count() % 2:
            return w
    return 0


def spans(D):
    out = [{0}]
    for s in range(1, 1 << len(D)):
        b = s & -s
        prev = out[s ^ b]
        out.append(prev | {v ^ D[b.bit_length() - 1] for v in prev})
    return out


def online(D, demands, weights, method, *, check=True, span=None, system=None):
    M = len(D)
    full = (1 << M) - 1
    pivots, H, nu = system or dictionary_system(D)
    if check and span is None:
        span = spans(D)
    w = tuple(map(Fraction, weights))
    slack, S, dual, trace = list(w), 0, Fraction(0), []
    for t, v in enumerate(demands):
        x, a = reduce(v, 0, pivots)
        assert x == 0
        while True:
            U = full ^ S
            order = list(indices(U))
            if method == "ge":
                order.sort(key=lambda j: (-slack[j], j))
            E_ge = conflict(H, a, order)
            if check:
                assert bool(E_ge) == (v not in span[S])
            if not E_ge:
                break
            if method == "ge":
                E = E_ge
            else:
                E = U
                if method == "slack-delete":
                    order.sort(key=lambda j: (slack[j], j))
                for j in order:
                    b = 1 << j
                    if E & b and v not in span[full ^ (E ^ b)]:
                        E ^= b
            js = list(indices(E))
            assert 1 <= len(js) <= nu + 1 and not E & S
            if check:
                assert v not in span[full ^ E]
                assert all(v in span[full ^ (E ^ (1 << j))] for j in js)
                if method != "lex":
                    dmax = max(min(slack[j] for j in indices(F))
                               for F in range(1, full + 1)
                               if not F & S and v not in span[full ^ F])
                    assert min(slack[j] for j in js) == dmax
            delta = min(slack[j] for j in js)
            dual += delta
            for j in js:
                slack[j] -= delta
            j = next(j for j in js if slack[j] == 0)
            S |= 1 << j
            trace.append((v, tuple(js), str(delta), j))
            assert all(x >= 0 for x in slack)
            assert all(slack[j] == 0 for j in indices(S))
        if check:
            assert all(u in span[S] for u in demands[:t+1])
    cost = sum(w[j] for j in indices(S))
    assert cost <= (nu + 1) * dual
    if check:
        opt = min(sum(w[j] for j in indices(s)) for s in range(full + 1)
                  if all(v in span[s] for v in demands))
        assert dual <= opt
    else:
        opt = None
    return cost, opt, trace


def main():
    methods = ("lex", "slack-delete", "ge")
    best = {x: (Fraction(0), None) for x in methods}
    counts = 0
    def trial(D, demands, w, span, system):
        nonlocal counts
        for method in methods:
            cost, opt, trace = online(D, demands, w, method, span=span, system=system)
            ratio = cost / opt
            if ratio > best[method][0]:
                best[method] = (ratio, (D, demands, w, cost, opt, trace))
        counts += 1
    for extras in combinations((3, 5, 6, 7), 2):
        D = (1, 2, 4) + extras
        span, system = spans(D), dictionary_system(D)
        for demands in product(range(1, 8), repeat=3):
            for w in ((1,)*5, (1,2,3,4,5), (101,100,100,100,100),
                      (5,4,3,2,1), (Fraction(3,2), 2, 3, 2, 1)):
                trial(D, demands, w, span, system)
    print(f"PASS exhaustive {counts} instances x {len(methods)} methods")
    for k, (r, example) in best.items():
        print(f"{k}: worst={r} ({float(r):.6f}); witness={example}")
    print("Gemini fan witness")
    D, v, w = (1,2,4,3,5), (1,), (101,100,100,100,100)
    for k in methods:
        print(k, online(D, v, w, k))
    print("Unique-choice tight family for max-min slack at nullity two")
    D = (1, 2, 4, 3, 6)
    for A in (4, 10, 100, 1000):
        w = (4*A-4, 4*A, 4*A+4, 4*A+1, 6)
        for k in ("slack-delete", "ge"):
            cost, opt, trace = online(D, (3,5), w, k)
            assert (cost, opt) == (12*A+5, 4*A+7)
            assert [j for _, _, _, j in trace] == [1,3,2]
            print(f"A={A} {k}: cost={cost} opt={opt} ratio={cost/opt}; trace={trace}")
    rng = Random(20261220)
    count0 = counts
    for _ in range(2500):
        D = tuple(rng.sample(range(1,16), rng.choice((6,7,8))))
        span, system = spans(D), dictionary_system(D)
        demands = tuple(rng.choice(sorted(span[-1] - {0})) for _ in range(3))
        w = tuple(rng.randrange(1,11) for _ in D)
        trial(D, demands, w, span, system)
    print(f"PASS randomized seeded {counts-count0} instances x {len(methods)} methods")
    for k, (r, example) in best.items():
        print(f"{k}: overall worst={r} ({float(r):.6f}); witness={example}")


if __name__ == "__main__":
    main()
