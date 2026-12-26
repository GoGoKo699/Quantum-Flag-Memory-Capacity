# A noisy qubit and an early classical record

A weak measurement followed by quantum storage improves the [phase channel's rate](capacity.md) at intermediate memory budgets. Does measuring part of a flag also help when the syndrome comes from a fixed code and the retained qubit is noisy?

**Theorem.** With any early instrument, immediate readout is optimal at every unflagged Bloch shrinkage $`0\le\lambda\le17/33`$. At the direct-storage crossing $`\lambda_* =36/[5(1+3\sqrt5)]`$ we obtain

```math
0.5125\le F_{\mathrm e}^{*}(\lambda_*)\lt 0.522792 .
```

The strict-improvement question at the crossing remains open. The number $`17/33`$ is a lower bound on where improvement can start.

## From one message to five decisions

Use the perfect $`[[5,1,3]]`$ code. An independent uniform pair of sites is replaced by maximally mixed qubits. A monitor knows just that pair and sends one qubit. Before data or syndrome arrive the receiver can retain an arbitrary classical record and one qubit subject to $`\mathcal D_\lambda(\rho)=\lambda\rho+(1-\lambda)I/2`$. There is no noise report, preshared entanglement, second message or postselection. All 160 pair and Pauli cases, including identities, enter logical entanglement fidelity.

[Quantum-Singleton-Metadata-Cost](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost/blob/293d65ead4b008cd0e4095d8fcb8ce84060b75e5/science/five_qubit_flag_memory.md) supplies the following reduction. The ten pairs are edges of the complete graph on five sites. Each nonzero syndrome asks for a class at a vertex $`v`$. One class contains the four incident edges. Each other class is a perfect matching of the remaining sites. Each partition occurs three times. In a syndrome sector the logical errors give four Bell projectors summing to the identity. Pulling the target overlap through any recovery gives four positive flag effects summing to the identity. Conversely one can measure those effects and correct the guessed Pauli.

For each row sum success over the ten edges, then sum the five rows to get $`S`$. Identical partitions can use the same decisions after relabeling. The zero syndrome contributes ten at optimum, so $`F_{\mathrm e}=(10+3S)/160`$. An immediate bit reaches $`S=24`$ by splitting the lexicographically ordered edges after the first five. The [direct theorem](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost/blob/293d65ead4b008cd0e4095d8fcb8ce84060b75e5/science/decagon_optimum.md) gives the noiseless optimum

```math
Q_{\max}=15+5(1+3\sqrt5)/4\lt24.64.
```

The [companion study](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost/blob/main/science/noisy_pair.md) treats the message geometry and weak measurements. Here we prove the arbitrary-instrument bound.

## Four early outcomes suffice

Refine the record to one Kraus operator per outcome. This only adds classical information, and a receiver can implement the refined instrument itself. The unitary part of each polar decomposition commutes through isotropic noise and can be absorbed into the final measurement. It suffices to keep the square-root output of

```math
E_i=w_i(I+f_i\cdot\sigma),\qquad
\sum_i w_i=1,\quad \sum_i w_i f_i=0,\quad \|f_i\|\le1 .
```

This uses the [instrument reduction](converse.md#reduce-a-collective-instrument-to-one-flag-branches). Refinement matters because a general subsequent channel need not commute with noise. General records follow by approximating the compact set of final measurement tuples by finite nets, merging branches using the same tuple and letting the mesh tend to zero.

Write $`t=\|f\|`$ and $`T_f=\sqrt{1-t^2}I+ff^T/(1+\sqrt{1-t^2})`$. A message with Bloch vector $`r_e`$ gives the unnormalized branch output, divided by $`w_i`$,

```math
\frac{(1+f\cdot r_e)I+\lambda(f+T_f r_e)\cdot\sigma}{2}.
```

This follows by multiplying in the eigenbasis of the effect. Sum these matrices by class at each vertex and optimize the four-effect measurement there. Call the sum of optimal row scores $`g(f)`$. For fixed messages the answer is the largest average of $`g`$ under a law of mean zero on the ball. Equivalently it is the smallest intercept of an affine majorant of $`g`$. The upper boundary of the convex hull of its compact graph has a supporting plane above the origin, an interior point of the ball. At most four contact points suffice by Carathéodory's theorem on that plane. The resulting effects sum to the identity. Compactness gives attainment. Optimizing the states for fixed measurements permits ten pure messages.

The two weak effects correspond to equal weights at $`f=\pm t\hat z`$. The [two-outcome receiver](achievability.md) motivates this restriction. It need not maximize the concave envelope.

## A quantitative bound past compatibility

Freeze the messages, refined instrument and final measurements. Let $`H`$ be their score at visibility $`1/2`$ and $`Q`$ their score at visibility one. We prove

```math
d=24-H\ge0,\qquad Q-24\le32d .
```

### A common early measurement

[Renner's qubit compatibility theorem](https://arxiv.org/html/2309.12290v2) realizes every qubit POVM at visibility one half by classical processing of the same parent measurement $`(I+n\cdot\sigma)\,d\omega(n)`$, with $`\omega`$ uniform on the unit sphere. Apply it after each filter before the syndrome. Sample all five classical decisions conditionally on its result. This gives a policy $`p`$, one class per vertex. The parent pulled back to the input has rank-one effects with unit directions $`u`$ and probability weights $`\mu`$ on the maximally mixed state. Thus $`\mathbb E u=0`$. Include random policy labels in this measure.

Let $`m_p(e)`$ count correct decisions on edge $`e`$. A policy pair scores at most $`\sum_e\max(m_p(e),m_q(e))`$ with a classical bit. The [exact check](../verification/pair_bound.py) tests all ordered pairs. The maximum is 24. Joining the maximizing pairs gives a triangle-free graph. If the score is $`24-k`$, at most $`4k`$ edges have equal rewards.

For two independent draws $`(u,p),(v,q)`$ from the parent, reweight by $`1-u\cdot v`$. The resulting law has mass one. Its expected optimal bit score upper bounds $`H`$. Indeed for any subset of outcomes let $`W`$ be its mass and $`V`$ its first moment. A message lands there with probability at most $`W+\|V\|`$. The reweighted pair hits it with probability $`2W-W^2+\|V\|^2`$. The difference is $`(W-\|V\|)(1-W-\|V\|)\ge0`$ by positivity of the effect and its complement. Apply this to every integer superlevel set of each reward and sum. This is the qubit simulation argument of the [immediate measurement bound](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost/blob/293d65ead4b008cd0e4095d8fcb8ce84060b75e5/science/five_qubit_flag_memory.md#exact-early-optimum).

Under independent sampling adjacency has probability at most one half. Moving the combined mass of two nonadjacent policies to the one with larger neighbor mass cannot lower this probability. Iterating leaves a clique of size at most two. Reweighting increases adjacency probability by at most $`\mathbb E(-u\cdot v)_+=\mathbb E|u\cdot v|/2`$. Nonadjacency costs at least one. With $`L=\mathbb E uu^T`$, top eigenvalue $`a`$, and $`P`$ the projection perpendicular to a top axis,

```math
\begin{aligned}
d&\ge (1-\mathbb E|u\cdot v|)/2\\
 &\ge (1-\mathrm{Tr}(L^2))/4\\
 &\ge \max\{(1-a)/4,\ a(1-a)/2\}.
\end{aligned}
```

Use $`1-|x|\ge(1-x^2)/2`$, then $`\mathrm{Tr}(L)=1`$ and bound the sum of squares of the smaller eigenvalues by the square of their sum.

### How much transverse signal survives?

Condition on a filter $`f`$. The parent direction is $`u=(f+T_f n)/(1+f\cdot n)`$ under the law $`(1+f\cdot n)d\omega(n)`$, ignoring null outcomes. Its mean is $`f`$. Centering and pairing opposite directions gives

```math
\begin{aligned}
\mathbb E[\|Pu\|^2\mid f]
&=\|Pf\|^2+\int\frac{\|P(T_f-ff^T)n\|^2}{1+f\cdot n}\,d\omega\\
&\ge\|Pf\|^2+(1-t^2)(2-\|Pf\|^2)/3\\
&\ge \tfrac23(\|Pf\|^2+1-t^2).
\end{aligned}
```

The average of the reciprocal denominators is at least one, the uniform second moment is $`I/3`$, and $`(T_f-ff^T)^2=(1-t^2)(I-ff^T)`$. At $`t=1`$ the conditional law is concentrated at $`f`$.

At visibility one pull the four decision effects back through the instrument separately for each vertex. Conditional on $`f`$ their normalized directions $`z`$ lie in the ball, with mean $`f`$ under the trace weights. Thus $`\mathbb E[\|Pz\|^2\mid f]\le\|Pf\|^2+1-t^2`$. Averaging gives $`\mathbb E\|Pz\|^2\le3(1-a)/2`$ in each row. The five rows need no joint measurement at visibility one.

Write the resulting input effects as $`a_{vj} I+y_{vj}\cdot\sigma`$. Within a row, $`Py_{vj}`$ is the correlation of $`Pz`$ with the indicator for label $`j`$. The indicator covariance matrix is $`\mathrm{diag}(a_v)-a_{v}a_{v}^T`$ with operator norm at most $`1/2`$ by its absolute row sums. Since $`\mathbb E z=0`$ after averaging the filters, Cauchy–Schwarz applied to each transverse coordinate gives $`\sum_j\|Py_{vj}\|^2\le\mathbb E\|Pz\|^2/2`$.

For edge $`e`$ sum its five correct effects to obtain $`A_e I+b_e\cdot\sigma`$. The class incidence map on row-centered coefficients has squared norm at most four. The verifier checks that the centered edge Gram matrix is four times the identity minus one quarter of the all-ones matrix. Two distinct edges agree in exactly one class, either a star or a matching. Hence

```math
\sum_e\|Pb_e\|^2\le4\sum_{v,j}\|Py_{vj}\|^2\le15(1-a).
```

### Paying for equal rewards

Draw two policies by applying the noiseless effective measurements to the two opposite eigenstates along the top axis, sampling each row separately. Put $`c_e=(m_p(e)-m_q(e))/2`$ and $`h_e=\|Pb_e\|`$. The expected half-sum of rewards is $`A_e`$ and the expected half-difference is the axial component of $`b_e`$. Optimizing the ten messages and using convexity in $`c_e`$ gives

```math
Q\le\sum_e(A_e+\|b_e\|)
\le\mathbb E\sum_e\left(\frac{m_p(e)+m_q(e)}2+
\sqrt{c_e^2+h_e^2}\right).
```

For $`|c_e|\ge1/2`$, the square root exceeds $`|c_e|`$ by at most $`h_e^2`$. At zero use $`h_e\le h_e^2+1/4`$. The extra quarters sum to at most the pair's deficit $`k`$ by the finite check. Thus $`Q\le24+15(1-a)`$.

If $`d\le1/50`$, then $`a\ge0.92`$ and $`a(1-a)\le2d\le0.04`$, forcing $`a\gt0.95`$. Hence $`15(1-a)\le32d`$. For larger $`d`$, folding the noiseless receiver into a single final measurement gives $`Q\le Q_{\max}\lt24.64`$, which also suffices.

## What the bound implies

At $`\lambda_0=17/33`$, the score is $`(32H+Q)/33\le24`$ by linearity. Extra depolarization is available to the receiver, so an immediate bit is optimal at all lower visibilities. For $`\lambda_0\le\lambda\le1`$ interpolate with the noiseless optimum to get

```math
F_{\mathrm e}^{*}(\lambda)\le\frac{41}{80}
+\frac{\lambda-\lambda_0}{1-\lambda_0}
\left(\frac{47+9\sqrt5}{128}-\frac{41}{80}\right).
```

At $`\lambda_*`$ even equality in the unrounded interpolation is impossible. It would require the noiseless optimum, whose two noncommuting sharp measurements force every early effect to be scalar. Indeed the joint effects with either sharp measurement are supported on its projectors. In the refined form all branches would then be random unitaries independent of the message, attaining at most the direct value $`41/80`$ at the crossing.

This finite result uses neither a long block nor an entropy rate. The [capacity curve](capacity.md) assumes independent binary phase flags and ideal storage. Its interior gain alone cannot settle the intermediate filters here.
