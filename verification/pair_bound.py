"""Integer certificate and filter checks for science/noisy-pair.md."""
from fractions import Fraction as F
from itertools import combinations, product

import numpy as np


def check_pair_bound():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    edges = list(combinations(range(5), 2))
    labels = []
    for v in range(5):
        a, b, c, d = sorted(set(range(5)) - {v})
        matchings = [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]
        labels.append([0 if v in e else 1 + next(j for j, pair in
                       enumerate(matchings) if e in pair) for e in edges])
    incidence = (np.array(labels)[:, None, :] == np.arange(4)[None, :, None]).astype(int)
    assert np.all(incidence.sum(axis=2) == [4, 2, 2, 2])
    # Four times the Gram matrix after projection off the four-class mean.
    uncentered = incidence.reshape(20, 10)
    assert np.array_equal(4 * uncentered.T @ uncentered - 5, 16 * np.eye(10) - 1)
    policies = np.array(list(product(range(4), repeat=5)))
    rewards = incidence[np.arange(5), policies].sum(axis=1)
    graph = np.zeros((len(policies), len(policies)), dtype=bool)
    for i, row in enumerate(rewards):
        deficits = 24 - np.maximum(rewards, row).sum(axis=1)
        assert np.all((rewards == row).sum(axis=1) <= 4 * deficits)
        graph[i] = deficits == 0
    assert graph.sum() == 360 and not graph.diagonal().any()
    assert not any((graph[i] & graph[j]).any() for i, j in zip(*np.where(graph)))
    assert F(19, 20) * F(1, 20) > F(2, 50)
    assert 30 / F(19, 20) < 32
    root = F(223606798, 100000000)
    assert root**2 > 5 and 15 + 5*(1 + 3*root)/4 < 24 + F(32, 50)
    lower = F(223606797, 100000000)
    assert lower**2 < 5
    lam, start = 36 / (5 + 15*lower), F(17, 33)
    upper = F(41, 80) + (lam-start)/(1-start) * ((47+9*root)/128 - F(41, 80))
    assert upper < F(522792, 1000000)
    print("1,048,576 policy pairs, 360 directed maximizers, no triangle.")
    print("Centered incidence, equal rewards and the 17/33 bound verified.")

    # Compare square-root Kraus multiplication with the Bloch formula.
    pauli = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    def spin(v):
        return np.einsum('i,ijk->jk', v, pauli)
    rng = np.random.default_rng(391)
    for t in [0, .001, .5, .996, 1]:
        for _ in range(20):
            n, r = rng.normal(size=(2, 3))
            f, r = t*n/np.linalg.norm(n), r/np.linalg.norm(r)
            s = np.sqrt(1-t*t)
            trans = s*np.eye(3) + np.outer(f, f)/(1+s)
            center = trans - np.outer(f, f)
            assert np.max(abs(center@center - s*s*(np.eye(3)-np.outer(f,f)))) < 1e-13
            k = ((np.sqrt(1+t)+np.sqrt(1-t))*np.eye(2)
                 + (np.sqrt(1+t)-np.sqrt(1-t))*spin(n/np.linalg.norm(n)))/2
            mat = k @ (np.eye(2)+spin(r)) @ k / 2
            noisy = float(lam)*mat + (1-float(lam))*np.trace(mat)*np.eye(2)/2
            expected = ((1+f@r)*np.eye(2) + float(lam)*spin(f+trans@r))/2
            assert np.max(abs(expected-noisy)) < 1e-13
    print("100 qubit filter and second-moment checks passed.")


if __name__ == "__main__":
    check_pair_bound()
