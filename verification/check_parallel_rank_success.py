#!/usr/bin/env python3
"""Check explicit threshold routing/filter circuits for known rank partitions.

The general optimality theorem is analytical. This script checks finite Gram,
PSD, isometry, hidden-history and full accepted Choi identities, not a proof of
the converse. It uses raw singlet permutations, not the cofactor formula, to
construct the physical maps.
"""
from __future__ import annotations

import itertools
import json
import math

import numpy as np

TOL = 2e-11


def partitions(n: int, smallest: int = 1):
    if n == 0:
        yield ()
    for r in range(smallest, n + 1):
        for remainder in partitions(n - r, r):
            yield (r,) + remainder


def binary_cost(d: int, r: int, s: int) -> float:
    a = 2 * r * s * (d + 1) / d**2
    b = (r*r+s*s) / d**2
    c = abs(r-s) * math.sqrt(r*s*(d+1)) / d**2
    return (d-1)*a + b + 2*math.sqrt(d-1)*c


def resource_matrix(ranks: tuple[int, ...], G: np.ndarray):
    """Numerically minimize the analytical two-variable SDP via Schur complement."""
    d = sum(ranks)
    labels = np.repeat(np.arange(len(ranks)), ranks)
    S = np.eye(len(ranks))[labels]
    evals, evecs = np.linalg.eigh(G)
    gs = (evecs*np.sqrt(evals)) @ evecs.T
    gi = (evecs/np.sqrt(evals)) @ evecs.T
    M = gs @ S @ S.T @ gs
    m = np.ones(d) / math.sqrt(d)
    P1 = np.outer(m, m)
    Pperp = np.eye(d) - P1
    # An orthonormal basis of the contrast subspace.
    ev, basis = np.linalg.eigh(Pperp)
    B = basis[:, ev > .5]
    A = B.T @ M @ B
    a, V = np.linalg.eigh(A)
    w = V.T @ B.T @ M @ m
    b = float(m @ M @ m)
    x_min = float(a[-1])
    significant = np.abs(w) > 1e-13
    a_use, w_use = a[significant], w[significant]
    def slope(x: float) -> float:
        if not len(a_use):
            return float(d-1)
        gap = x-a_use
        if np.any(gap <= 0):
            return -math.inf
        return float(d-1-np.sum(w_use*w_use/(gap*gap)))
    if slope(x_min) >= 0:
        x = x_min
    else:
        lo = x_min
        hi = lo + 1
        while slope(hi) < 0:
            hi = lo + 2*(hi-lo)
        for _ in range(100):
            mid = (lo+hi)/2
            if slope(mid) < 0:
                lo = mid
            else:
                hi = mid
        x = hi
    y = b + float(np.sum(w_use*w_use/(x-a_use))) if len(a_use) else b
    C = (d-1)*x+y
    X = (x*Pperp+y*P1) / C
    condition = X-M/C
    if np.linalg.eigvalsh(condition)[0] < -TOL:
        raise AssertionError("Schur-complement resource is not feasible")
    return 1/C, X, gi, gs


def signed_routing(d: int):
    perms = list(itertools.permutations(range(d)))
    Ws = []
    for k in range(d):
        Wk = np.zeros((d,)*(d+2))
        for j in range(d):
            for pi in perms:
                parity = sum(pi[i] > pi[l] for i in range(d) for l in range(i+1,d))
                Q = list(pi[:-1])
                Q.insert(k,j)
                Wk[tuple(Q)+(pi[-1],j)] = (-1)**(parity+d-1-k)/math.sqrt(math.factorial(d))
        Ws.append(Wk)
    return np.array(Ws).reshape(d,d**d,d,d), perms


def run():
    rng = np.random.default_rng(1087)
    cases = []
    worst_gram = worst_isometry = worst_filter = worst_kraus = worst_choi = worst_trace = 0.
    distinct_checked = repeated_checked = 0
    for d in (2, 3, 4, 5):
        W, perms = signed_routing(d)
        G = (1+1/d)*np.eye(d)-np.ones((d,d))/d
        gram = np.einsum('iqbx,jqcx->ibjc',W,W,optimize=True)
        gram_ref = np.einsum('ij,bc->ibjc',G,np.eye(d))
        gram_err = float(np.max(abs(gram-gram_ref)))
        if gram_err > TOL:
            raise AssertionError("signed-wire Gram identity")
        worst_gram = max(worst_gram, gram_err)
        # Two distinct seeded complex bases at every dimension and partition.
        for basis_id in range(2):
            U, _ = np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
            for ranks in partitions(d):
                if len(ranks) < 2:
                    continue
                k = len(ranks)
                p, X, gi, gs = resource_matrix(ranks, G)
                if k == 2 and abs(p - 1/binary_cost(d,*ranks)) > TOL:
                    raise AssertionError("binary closed form")
                if len(set(ranks)) == 1 and abs(p-1/(d*ranks[0])) > TOL:
                    raise AssertionError("balanced optimum")
                H = gi @ X @ gi
                v = np.linalg.cholesky(H)  # row i is the real control vector v_i
                V = np.einsum('im,iqbx->mqbx',v,W)
                isometry_err = float(np.max(abs(np.einsum('mqbx,mqby->xy',V,V)-np.eye(d))))
                if isometry_err > TOL:
                    raise AssertionError("prepared map not isometric")
                worst_isometry = max(worst_isometry, isometry_err)
                canonical = tuple(np.repeat(np.arange(k),ranks))
                # Every possible coarse string with the supplied counts must give
                # a physical joint filter, independent of the unknown basis.
                filters = {}
                for labels in set(itertools.permutations(canonical)):
                    A = np.eye(k)[list(labels)]
                    L = math.sqrt(p)*A.T@np.linalg.inv(v.T)
                    F = np.einsum('am,mqbx->aqbx',L,V)
                    filter_err = max(0., -float(np.linalg.eigvalsh(np.eye(d)-L.T@L)[0]))
                    resource_err = max(0., -float(np.linalg.eigvalsh(X-p*gs@A@A.T@gs)[0]))
                    mat_err = float(np.max(abs(F-math.sqrt(p)*np.einsum('ia,iqbx->aqbx',A,W))))
                    if max(filter_err,resource_err,mat_err) > TOL:
                        raise AssertionError("unphysical control filter or incorrect tensor")
                    worst_filter = max(worst_filter, filter_err,resource_err,mat_err)
                    filters[labels] = F
                # Complete permutation histories at every dimension, plus all
                # repeats through d=4 and seeded repeated samples for d=5.
                hists = list(itertools.product(range(d),repeat=d)) if d<=4 else perms+[
                    tuple(z) for z in rng.integers(0,d,size=(100,d)) if len(set(z))<d
                ]
                fine_labels = np.array(canonical)
                projectors = []
                offset = 0
                for rank in ranks:
                    u = U[:,offset:offset+rank]
                    projectors.append(u@u.conj().T)
                    offset += rank
                J = np.zeros((k,d*d,d*d),complex)
                sumeffect = np.zeros((d,d),complex)
                for h in hists:
                    labels = tuple(fine_labels[list(h)])
                    if labels not in filters:
                        # The circuit rejects this report prior to the filter.
                        if len(set(h)) == d:
                            raise AssertionError("distinct history has invalid counts")
                        continue
                    F = filters[labels]
                    br = U[:,h[0]].conj()
                    for z in h[1:]:
                        br = np.kron(br,U[:,z].conj())
                    Ks = np.einsum('q,aqbx->abx',br,F)
                    determinant = np.linalg.det(U[:,h].conj().T)
                    err = float(np.max(abs(Ks-math.sqrt(p/math.factorial(d))*determinant*np.array(projectors))))
                    worst_kraus = max(worst_kraus,err)
                    if err>TOL:
                        raise AssertionError("hidden fine-history contraction")
                    if len(set(h))==d:
                        distinct_checked += 1
                    else:
                        repeated_checked += 1
                    K = Ks.reshape(k,d*d)
                    J += np.einsum('ab,ac->abc',K,K.conj())
                    sumeffect += np.einsum('abx,aby->xy',Ks.conj(),Ks)
                target = np.array(projectors).reshape(k,d*d)
                choi_err = float(np.max(abs(J-p*np.einsum('ab,ac->abc',target,target.conj()))))
                trace_err = float(np.max(abs(sumeffect-p*np.eye(d))))
                worst_choi = max(worst_choi,choi_err)
                worst_trace = max(worst_trace,trace_err)
                if max(choi_err,trace_err) > TOL:
                    raise AssertionError("complete accepted Choi map or success trace")
                baseline=1/(d*max(ranks))
                causal_bound=d/sum(r*(d-r+1) for r in ranks)
                if p+TOL < baseline or p > causal_bound+TOL:
                    raise AssertionError("comparison bounds")
                cases.append(dict(d=d,ranks=ranks,basis=basis_id,parallel_success=p,
                                  rank_oblivious_success=baseline,causal_upper_bound=causal_bound))
    return dict(status="pass",case_count=len(cases),distinct_fine_histories=distinct_checked,
                repeated_fine_histories=repeated_checked,max_gram_error=worst_gram,
                max_isometry_error=worst_isometry,max_filter_error=worst_filter,
                max_kraus_error=worst_kraus,max_choi_error=worst_choi,max_success_error=worst_trace,
                binary_asymptotic_d_times_p=[dict(d=d,value=d/binary_cost(d,1,d-1)) for d in (10,100,1000,10000)],
                cases=cases,scope="Finite circuit and complete Choi checks, not an independent proof of optimality.")


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
