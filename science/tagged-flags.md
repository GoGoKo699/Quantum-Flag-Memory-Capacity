# Memory allocation for tagged flags

A receiver can sometimes identify the quality of an incoming error flag without measuring its quantum state. For example, a detector can report which calibrated collection mode supplied the flag. The record then tells the receiver how to use a limited quantum memory, and can convey information about the error in its own right.

## Model and capacity

In each use, a pair of classical variables $`(T,X)`$ is drawn independently of the input and of the other uses. The tag $`T`$ has a finite alphabet with probabilities $`w_t`$, and the conditional phase-error probability is $`p_t=\Pr(X=1\mid T=t)`$. The data undergo $`Z^X`$. The receiver obtains $`T`$ and a calibrated pure flag $`|\psi_{t,X}\rangle`$ before the [memory cut](model.md#timing-and-memory). The flag overlap in class $`t`$ is $`c_t=|\langle\psi_{t,0}|\psi_{t,1}\rangle|`$. The sender receives neither variable. The dimension of the retained quantum register is at most $`2^{\lfloor nq\rfloor}`$ for every block and classical record. The receiver may retain all tags and records classically.

Write $`C_t(u)=C_{p_t,c_t}(u)`$ for the [single-class curve](capacity.md) and $`\chi_t`$ for the corresponding full-storage threshold. For a deterministic error or orthogonal flags, set $`C_t=1`$ and $`\chi_t=0`$. For identical flags, set $`C_t=1-h_2(p_t)`$ and $`\chi_t=0`$. All three classes can be handled without quantum memory. Then the reliable quantum capacity is

```math
C_{\mathrm{tag}}(q)=
\max_{\substack{0\le u_t\le\chi_t\\ \sum_t w_t u_t\le q}}
\sum_t w_t C_t(u_t).
```

The rate counts logical qubits per original channel use, including every tag type. When the solution is interior, the marginal gains $`C_t'(u_t)`$ are equal. A saturated class has terminal marginal gain at least as large as the common marginal gain. Classes can therefore use substantially different amounts of memory even when they occur equally often.

## Upper bound with one shared quantum register

Let $`Y`$ be the classical output of any joint early instrument and let $`Q`$ be its quantum output. We can append $`T^n`$ to $`Y`$ for free. The [fixed-instrument coding converse](converse.md#reduce-coding-to-conditional-phase-entropy) applies to the resulting channel with output tags. Its maximal coherent information is $`n-H(X^n\mid T^nYQ)`$. This reduction uses only the controlled phase-error form and covers arbitrary CPTP encoders and decoders.

For each site, fix the entire tag sequence and a value of the earlier error labels. Conditional on these values, the earlier flag states are known, the later flag states can be replaced with the corresponding conditional average states, and the current flag is drawn with prior $`p_t`$ for the current tag $`t`$. This produces a valid one-flag instrument. Crucially, this construction is used in the converse while the actual receiver still has no access to the earlier labels.

Average the per-site terms $`H(X_i\mid Y,T^n,X_{\lt i})`$ and $`I(X_i;Q\mid Y,T^n,X_{\lt i})`$ over the conditional tag patterns and earlier labels, grouping each site contribution by $`T_i=t`$. Denote the normalized class contributions by $`a_t`$ and $`u_t`$, respectively. For a nondegenerate class, the [one-flag entropy bound](converse.md#optimize-the-two-entropies) applies to the combined class average. The mean reference Bloch vector for each induced instrument is the same within that class. Jensen's inequality and monotonicity of the envelope in its entropy argument give

```math
a_t\ge F(x_t,u_t),\qquad
x_t=2c_t\sqrt{p_t(1-p_t)},\qquad
u_t\le\chi_t .
```

For a degenerate class, its outputs can convey no more than the classical value of a known or perfectly distinguishable error, or no information at all for identical flags. Such a class contributes at most $`C_t`$ to the coherent-information rate without using memory. Conditional information attributed to perfectly distinguishable flags can be dropped from the budget inequality.

The chain rule charges the same register once, even though the induced instruments can differ from site to site and pattern to pattern.

```math
\begin{aligned}
\sum_t w_t u_t &\le \frac{1}{n} I(X^n;Q\mid T^nY)\le q,\\
1-\frac{1}{n}H(X^n\mid T^nYQ)&\le
\sum_t w_t C_t(u_t).
\end{aligned}
```

The vanishing-infidelity limit of the coding converse proves the asserted upper bound.

## Attainment under a hard dimension cap

Choose a feasible allocation, initially with strict budget slack if $`q>0`$. Apply the [attaining instrument](achievability.md#tune-the-measurement-to-the-storage-rate) for class $`t`$ to each flag of that class. The instrument gives a classical outcome and, conditional on that outcome, a pure residual ensemble. Its average spectrum can be made independent of the outcome by an outcome-controlled rotation. If a class reaches its full-storage threshold, use the identity instrument. A class assigned zero quantum memory keeps only the outcome.

Group the residuals by the observed tags and compress each group at an entropy rate with a fixed small slack. Choose a typical set of tag patterns narrow enough that the sum of the rounded group sizes fits $`\lfloor nq\rfloor`$ on every typical pattern. All classes of positive weight grow linearly on that set. The rotated residuals within a class have a common average state, so Schumacher compression preserves the reference and the classical records with error tending to zero. On atypical patterns the receiver uses a fixed placeholder and declares a decoding failure. Their total probability vanishes and the quantum dimension constraint still holds on every pattern. At $`q=0`$ the classical instruments already need no quantum storage.

Before compression, $`(X,T,Y,F)`$ is an independent identically distributed classical–quantum source, with $`F`$ the residual at a single site. Linear hashing with decoder side information $`TYF`$ gives one fixed stabilizer syndrome of length approaching $`nH(X\mid TYF)`$. The code is chosen for the averaged source and needs no tag at the encoder. A decoder decompresses if needed, extracts the syndrome from the noisy data and uses it with the retained side information to identify and correct the phase error. The total infidelity vanishes, including compression errors and atypical patterns. Finally, continuity in the entropy allocations removes the slack in the rate formula.

## What the tag can be worth

Consider two equally likely classes with fair errors and overlaps $`0.20`$ and $`0.98`$. With tags revealed, independent immediate measurements give $`C_{\mathrm{tag}}(0)=0.473644`$ logical qubits per use. Now suppose the two classes share the same flag basis and the receiver never sees the tag. For each error label the receiver obtains the mixture over classes. Let

```math
x=\sum_t w_t c_t,\qquad
z=\sum_t w_t\sqrt{1-c_t^2}.
```

The two mixed flags are $`(I+x\sigma_z\mathbin{\pm} z\sigma_x)/2`$. Even with unrestricted quantum memory their dephasing capacity equals their Holevo information $`f(x)-f(\sqrt{x^2+z^2})`$, where $`f(r)=h_2((1+r)/2)`$. The fixed-instrument dephasing bound with all flags retained proves the upper bound. The linear-syndrome argument using the whole flag attains it. Here the value is $`0.319083`$ logical qubits per use.

At zero memory the hidden-tag capacity equals $`1-f(z)`$, which is $`0.267594`$ in this example. To see this, take a symmetric pure flag pair with the same $`\sigma_x`$ contrast $`z`$ and common $`\sigma_z`$ coordinate $`\sqrt{1-z^2}`$. A random application of $`\sigma_x`$ shrinks this common coordinate to $`x`$ and preserves the contrast. The noisy flags cannot yield more classical information than the pure pair, even after an arbitrary collective measurement. Measuring $`\sigma_x`$ at each site attains the pure pair's zero-memory rate. This uses the known symmetric binary accessible-information result. For any nonconstant class contrasts, the rate with the tag exceeds the hidden-tag zero-memory rate by strict convexity of $`1-f`$.

For a separate allocation example, take overlaps $`0.20`$ and $`0.80`$ with the same weights and priors. At $`q=0.20`$, the optimal class allocations are approximately $`0.01601`$ and $`0.38399`$ qubits per member of each class. They attain $`0.68465`$ logical qubits per use, compared with $`0.66466`$ when the same memory is allocated to each class. The [verification script](../verification/run_all.py) checks both examples.

The theorem assumes independently sampled calibrated tags and pure conditional flags, with ideal processing and unrestricted classical retention. The hidden-tag calculation uses the common-basis symmetric model specified above. Mixed conditional flags and tags revealed after the memory cut require separate converses.
