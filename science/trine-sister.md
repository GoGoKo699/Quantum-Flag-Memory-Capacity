# Equatorial trine flags and the memory cut

The phase and trine models use the same receiver timing. The early instrument can retain its entire classical record $`Y`$ and a quantum register $`M`$ of dimension $`D_n`$. It receives the data and can measure the syndrome after this cut. A register held coherently across the cut contributes to $`D_n`$. The asymptotic budget is $`q=\limsup_n n^{-1}\log_2 D_n`$.

| | Binary phase flags | Equatorial trine flags |
| --- | --- | --- |
| Physical errors | $`I,Z`$ with probabilities $`1-p,p`$ | $`X,Y,Z`$ with probability $`1/3`$ each |
| Flag states | Two pure states with overlap $`c`$ | Three pure equatorial states with squared pairwise overlap $`1/4`$ |
| Immediate flag readout | Capacity $`C(0)`$ given by the binary theorem | Zero capacity by the shared-flag extension |
| Full flag access | Capacity $`1-h_2(p)+\chi`$ | Capacity $`\log_2(4/3)`$ |
| Interior memory | The exact capacity strictly exceeds endpoint time-sharing for $`0\lt p,c\lt1`$ and $`0\lt q\lt \chi`$ | The raw error-string hashing rate equals endpoint time-sharing. Encoded inputs require a separate analysis. |

## An entropy bound on the raw error string

Whenever each early outcome has one Kraus operator $`K_y`$, the equatorial trine's maximally mixed flag average makes the outcome probability $`\mathrm{Tr}(K_y^\dagger K_y)/2^n`$. Normalize $`K_y^\dagger K_y`$ to a state $`\tau_y`$. The trine POVM with effects $`(2/3)|f_j\rangle\langle f_j|`$, applied site by site to $`\tau_y`$, gives the conditional raw error distribution $`E^n|Y=y`$. The entropy of $`\tau_y`$ equals the entropy of the average residual quantum state for this outcome. Refining a multi-Kraus outcome to include its Kraus index preserves the memory dimension and can only improve the decoder's side information.

For a one-qubit state $`\tau`$, the trine POVM $`T`$ obeys
```math
H(T(\tau)) \ge 1+(\log_2 3-1)S(\tau).
```
The lower bound is tight at the maximally mixed state and at a pure state orthogonal to a trine flag. Applying the inequality to each qubit conditional on the earlier POVM outcomes gives the product bound. Data processing ensures that conditioning on the earlier measurement outcomes leaves at least as much entropy as conditioning on those qubits before measurement. Hence
```math
H(E^n|Y) \ge n+(\log_2 3-1)S(M|Y).
```
The Kraus-resolved conditional residual states are pure for each physical error, so $`H(E^n|YM)=H(E^n|Y)-S(M|Y)`$. The resulting raw hashing rate obeys
```math
1-\frac{H(E^n|YM)}{n}
\le \log_2(4/3)\frac{S(M|Y)}{n}
\le \log_2(4/3)\frac{\log_2 D_n}{n}.
```
Keeping all flags on a designated fraction of the uses and reading the other flags with the POVM orthogonal to the trine attains this bound for $`0\le q\le1`$ in the asymptotic limit. An orthogonal-trine outcome leaves two equiprobable errors and needs no quantum storage. Each fully retained flag contributes one bit of Holevo information about the raw label. [Trine proof and scope](https://github.com/GoGoKo699/Quantum-Trine-Flag-Capacity/blob/9642fbb6d9d087a9602994ab4cb987ec6859c6b5/science/memory-converse.md)

## Why the encoded question is separate

In the binary model, the receiver's phase channel is degradable after any fixed early instrument. A computational-basis measurement of the data simulates its complement. Pauli covariance and concavity then show that the maximally mixed physical input is optimal. See the [binary converse](converse.md).

For a designated split of fully kept flags and separately measured flags, degradability of the former and antidegradability of the latter give the same time-sharing upper bound for arbitrary encoded inputs. The joint trine calculation compares the raw label entropy to the memory budget. For a stabilizer code with $`k`$ logical qubits, the coherent information is $`k-H(L|S,Y,M)`$ per block, where $`S`$ is the syndrome and $`L`$ identifies the residual logical Pauli operator. Errors differing by a stabilizer are assigned to the same logical error within a syndrome. This change of entropy is the place to look for a gain from degeneracy. At $`q=1/2`$, the $`ZZ`$ two-use numerical search and the tested longer codes stay below the matched $`0.2075187496`$ qubits per use. See the [sister repository](https://github.com/GoGoKo699/Quantum-Trine-Flag-Capacity) for the instruments and checks.
