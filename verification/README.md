# Reproduce the numerical checks

From the repository root, run with Python 3 and NumPy installed.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

The script checks the two-outcome construction for 100 choices of prior, flag overlap, and memory. It samples 1,680 joint instruments on up to three flags, using a fixed random seed and including mixed residual states, and compares their coherent information with the memory bound. It also checks the finite compression dimension and binomial tail inequalities on 36 cases.

For [tagged flags](../science/tagged-flags.md), it checks the optimal two-class allocation, the advantage of revealing the tag, and the upper bound for 60 joint instruments on a fixed heterogeneous three-flag pattern.

For uniform phase errors and overlap $`0.8`$, the computed rate at $`0.20`$ retained flag qubits per use is $`0.380322417`$. The immediate measurement and endpoint time-sharing rates are $`0.278071905`$ and $`0.359490021`$, respectively.

The [trine sister’s checks](https://github.com/GoGoKo699/Quantum-Trine-Flag-Capacity/tree/main/verification) reproduce a separate raw-hashing bound and stabilizer examples for uniform $X,Y,Z$ noise. Compare the values under the common memory timing rule in the [science comparison](../science/trine-sister.md).

The [proof](../science/converse.md) establishes the converse for every instrument in the model. The sampled instruments check numerical identities and inequalities on the tested instances.

## Noisy pair flags

The same command runs [pair_bound.py](pair_bound.py). It checks all ordered policy pairs, the equal-reward inequality, triangle exclusion, the centered incidence matrix and the endpoint arithmetic. It compares 100 Bloch updates with direct Kraus multiplication at absolute tolerance 1e−13. The [proof](../science/noisy-pair.md) supplies the passage to general instruments. No numerical search certifies an optimum at the crossing.
