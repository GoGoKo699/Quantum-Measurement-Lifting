# Approximate lifting for full-rank detectors

A full-rank destructive detector cannot produce a varying square-root update exactly with any finite number of calls. At fixed detector noise, the optimal error decreases inversely with the query count. Classical calibration attains this rate without querying the unknown data. Even a processor that accepts arbitrarily rarely cannot improve the order of the conditional error.

## Reference-sensitive error

Fix the dimension $`d\ge 2`$ and a labelled POVM $`E=\{E_a\}_{a=1}^k`$ with every effect strictly positive. Its unitary orbit consists of $`E_a(U)=UE_aU^\dagger`$ for unknown $`U\in U(d)`$. Suppose at least one $`E_a`$ is nonscalar. A detector call consumes its quantum input and returns a label with the corresponding Born probability. Calls are memoryless and obey the same access model as in the [exact theorem](model.md). The target channel is the labelled square-root instrument

```math
\mathcal L_U(\rho)=
\sum_{a=1}^k |a\rangle\langle a|\otimes
\sqrt{E_a(U)} \rho \sqrt{E_a(U)} .
```

Given one unknown data register, possibly entangled with a reference, let $`\mathcal S_U`$ be the accepted labelled CP map of a causal processor using at most $`N`$ calls. Define $`p_U=\mathrm{Tr}(J(\mathcal S_U))/d`$, its success probability on the maximally mixed data input. For input-independent heralding, this is the success probability on every input. Require $`p_U\gt 0`$ at every $`U`$ and measure the error by

```math
\|\mathcal S_U-p_U\mathcal L_U\|_\diamond\le \epsilon p_U
\qquad\text{for every } U .
```

The diamond norm is unhalved. For constant success probability across inputs this is precisely the diamond error of the conditional channel. With input-dependent acceptance the inequality instead defines a linear relative error guarantee. It compares physical CP maps before normalization and does not assume that nonlinear conditioning is a channel.

**Theorem.** For a fixed orbit as above, the least achievable worst-case error is $`\Theta_E(1/N)`$ as $`N`$ grows. The deterministic upper bound uses known probe states and a known-operation calibration circuit. The lower bound permits coherent memory, adaptive calls, input-dependent accepted effects under the same relative-map guarantee, and arbitrarily small positive $`p_U`$. The constants may depend on the labelled effects and the dimension.

For example, $`E_a(U)=\eta P_a(U)+(1-\eta)r_a I/d`$, where $`P_a(U)`$ is a nontrivial PVM, $`r_a`$ its rank and $`0\lt \eta\lt 1`$ fixed, satisfies the assumptions. This theorem holds $`\eta`$ fixed as the budget grows. The [near-projective theorem](near-projective.md) fixes the budget and takes $`\nu=1-\eta`$ to zero, recovering the role of the exact query threshold. When all the effects are scalar, the orbit is a single known instrument.

## Calibrate before acting on the data

Use $`m=\lfloor N/d^2\rfloor`$ shots on each of $`d^2`$ pure probe states. These are the computational basis states and, for each $`i\lt j`$, the two superpositions

```math
\frac{|i\rangle+|j\rangle}{\sqrt 2},
\qquad
\frac{|i\rangle+i|j\rangle}{\sqrt 2}.
```

The first group measures the diagonal entries. Subtract half the sum of the relevant diagonal frequencies from the two pair frequencies to estimate the real part and negative imaginary part of the effect's $`(i,j)`$ entry, respectively. Use the conjugate values below the diagonal. Denote the estimates by $`\widehat E_a`$. They are Hermitian and unbiased. They sum exactly to $`I`$ because the frequencies over labels sum to one on each probe. With $`\Delta_a=\widehat E_a-E_a(U)`$, independent bounded shots give $`\mathbb E\|\Delta_a\|_F^2=O_d(1/m)`$ uniformly in $`U`$. The estimates have a uniform operator norm bound for fixed $`d`$.

Check whether all estimated effects are positive semidefinite. If so, implement their square-root instrument. Otherwise implement the fixed POVM with all effects $`I/k`$. For either chosen POVM $`\widetilde E`$, the known isometry

```math
|\psi\rangle\longmapsto\sum_a |a\rangle\otimes
\sqrt{\widetilde E_a} |\psi\rangle
```

extends to a unitary with an initialized label register. Measure that register in its computational basis and return the label and quantum system. Only this known circuit acts on the unknown data. The calibration record is discarded from the output interface. Every branch of calibration produces a trace-preserving labelled instrument, including the fallback. The [qubit example](../learning/WORKED_EXAMPLE.md#binary-noisy-detector) supplies an explicit rotation circuit.

### Why averaging gives inverse-query error

Write $`\gamma=\min_a\lambda_{\min}(E_a)\gt 0`$ for the proof. On the good event $`\max_a\|\Delta_a\|\le\gamma/2`$, the estimate is physical. Along the segment from $`E_a(U)`$ to $`\widehat E_a`$ the spectrum is bounded below by $`\gamma/2`$. The probability of its complement is $`O_{d,k,\gamma}(1/m)`$ by the second-moment estimate. The algorithm itself does not need to know $`\gamma`$.

The first-order expansion of the square root with operator-norm remainder $`O_\gamma(\|\Delta_a\|^2)`$ follows from

```math
\sqrt X=\frac{1}{\pi}\int_0^\infty X(X+tI)^{-1}t^{-1/2}\mathrm{d}t .
```

Indeed, writing $`R_X=(X+tI)^{-1}`$ gives $`R_{X+\Delta}=R_X-R_X\Delta R_X+R_X\Delta R_X\Delta R_{X+\Delta}`$. Substitution into $`X(X+tI)^{-1}=I-tR_X`$ gives a linear term in $`\Delta`$ and bounds the integrated remainder by a constant times $`\|\Delta\|^2\int_0^\infty t^{1/2}(\gamma/2+t)^{-3}dt`$.

The same expansion in each map $`\sqrt{E_a} (\cdot)\sqrt{E_a}`$ gives a linear term in $`\Delta_a`$ and a quadratic remainder in diamond norm, since $`\|A(\cdot)B\|_\diamond\le\|A\|\|B\|`$. Sum these bounds over the finite labels. Before conditioning on the good event, the linear term averages to zero by unbiasedness. Its contribution removed on the bad event is $`O_{d,k,\gamma}(\Pr[\mathrm{bad}])`$ by boundedness of the estimates. The actual and ideal labelled channels differ by at most two on the bad event. The averaged physical channel thus has uniform error $`O_{d,k,\gamma}(1/N)`$ and success one. A guarantee on each calibration record would be a different task.

### Implementation resources

The calibration uses $`d^2m`$ destructive calls with known probes and one classical accumulator per probe and label. One $`d`$-dimensional data register is retained until the estimated circuit is ready. A direct qubit implementation uses $`\lceil\log_2d\rceil`$ data qubits and $`\lceil\log_2k\rceil`$ label qubits, plus workspace for gate synthesis and a probe register used during calibration. Matrix reconstruction, diagonalization and unitary synthesis are known classical and quantum operations. At fixed $`d,k`$, compiling the retrieval circuit to diamond error $`O(1/N)`$ preserves the query rate. Their dependence on dimension and gate set is separate from the detector query count.

## Converse under arbitrary heralding

The proof represents the detector by a classical random program and proves a separate conditional error bound for every possible program record. This makes the bound independent of how rarely the processor accepts.

### Simulate each destructive call with a classical program

Choose a fixed $`\eta\in(0,1)`$ sufficiently close to one that the matrices

```math
F_a=\frac{\mathrm{Tr}(E_a)}{d}I+
\frac{E_a-(\mathrm{Tr}(E_a)/d)I}{\eta}
```

are positive. They sum to $`I`$. For the noisy projective case one may instead use $`F_a=P_a`$ and the given $`\eta`$. Let $`W\in U(d)`$ have Haar density proportional to $`\exp(\lambda \mathrm{Re}(\mathrm{Tr}(W)))`$. Because the distribution is conjugation invariant, its conjugation twirl is scalar on the complex traceless matrices. One way to see irreducibility there is that diagonal-unitary phases separate off-diagonal matrix units, and changes of basis and permutations generate all remaining traceless matrices from any one. The twirl fixes the identity and preserves adjoints. Therefore its form is

```math
\mathbb E[WXW^\dagger]=
\eta_\lambda X+(1-\eta_\lambda)\frac{\mathrm{Tr}(X)}{d}I
```

for real $`\eta_\lambda`$. The coefficient is continuous in $`\lambda`$ and equals zero at $`\lambda=0`$. It tends to one as $`\lambda`$ increases, because $`\mathrm{Re}(\mathrm{Tr}(W))`$ uniquely maximizes at $`I`$, where the conjugation is the identity. To check concentration, the measure outside any neighborhood of $`I`$ decays exponentially relative to a smaller open neighborhood with a strictly higher minimum of $`\mathrm{Re}(\mathrm{Tr}(W))`$. Thus some finite $`\lambda\gt 0`$ has $`\eta_\lambda=\eta`$.

Draw $`V=UW`$ independently per call and use the ordinary measurement with known effects $`\{VF_a V^\dagger\}`$. Its average effects equal $`E_a(U)`$, so its average quantum-to-classical channel is exactly the supplied channel on any input, including one entangled with the processor. Pad unused slots with discarded dummy calls. For each fixed full record $`z=(V_1,\ldots,V_N)`$, replacing the slots by these known channels gives a trace-nonincreasing CP map $`\mathcal S_z`$ independent of $`U`$ once $`z`$ is given. Averaging independent slot substitutions gives $`\mathcal S_U=\mathbb E[\mathcal S_z\mid U]`$ by linearity in each channel slot, including for adaptive circuits. The positivity argument below would still apply to any CP map chosen after seeing the entire record.

### Bound the spread conditional on every record

Choose an effect $`E_a`$ whose square root $`B=\sqrt{E_a}`$ has unequal eigenvalues $`b_1,b_2`$ along orthogonal vectors $`e_1,e_2`$. Set $`v=(e_1+e_2)/\sqrt 2`$ and $`H=|v\rangle\langle v|`$. Restrict to the circle $`U_\theta=e^{i\theta H}`$ with uniform prior for $`\theta\in[0,2\pi)`$. The conditional density of $`\theta`$ given $`z`$ is proportional to

```math
\exp\left(\lambda\mathrm{Re}\left(
\mathrm{Tr}\left[U_\theta^\dagger\sum_i V_i\right]\right)\right).
```

Using $`U_\theta^\dagger=I-H+e^{-i\theta}H`$ shows that this is a von Mises density proportional to $`\exp(\kappa\cos(\theta-\mu))`$ for some center $`\mu`$. Its concentration $`\kappa=\lambda|\mathrm{Tr}(H\sum_i V_i)|`$ is at most $`\lambda N`$ on every record because $`H`$ is rank one and each $`V_i`$ is unitary.

Write $`\Pi_\theta=|\psi_\theta\rangle\langle\psi_\theta|`$ for the normalized ideal Choi ray of label $`a`$. The vector $`\psi_\theta=\mathrm{vec}(U_\theta B U_\theta^\dagger)/\sqrt{\mathrm{Tr}(E_a)}`$ has three orthogonal components with phases $`1`$, $`e^{i\theta}`$ and $`e^{-i\theta}`$. They arise from the diagonal and off-diagonal blocks relative to $`H`$. Both off-diagonal components have squared norm

```math
s=\frac{(b_1-b_2)^2}{4\mathrm{Tr}(E_a)}>0.
```

Indeed, $`(I-H)Bv`$ is $`(b_1-b_2)(e_1-e_2)/(2\sqrt 2)`$. The overlap of two such Choi vectors is $`u=1-2s(1-\cos(\theta-\phi))`$, a real number in $`[0,1]`$ since the vectors represent positive matrices with unit Frobenius norm.

Let $`R_z=\mathbb E[\Pi_\theta\mid z]`$ and $`r=\mathbb E[\cos(\theta-\mu)\mid z]`$. For independent posterior draws $`\theta,\phi`$, the squared overlap has mean $`\mathrm{Tr}(R_z^2)`$ and $`\mathbb E[\cos(\theta-\phi)\mid z]=r^2`$ by reflection symmetry. Now $`1-u^2\ge 1-u`$, so $`1-\mathrm{Tr}(R_z^2)\ge 2s(1-r^2)`$. Periodic integration by parts with $`t=\theta-\mu`$ gives $`r=\kappa\mathbb E[\sin^2 t\mid z]\le 2\kappa(1-r)`$. This also shows $`r\ge 0`$. It follows that $`1-r^2\ge 1/(2\kappa+1)`$. Combining $`\lambda_{\max}(R_z)\le\sqrt{\mathrm{Tr}(R_z^2)}`$ with $`1-\sqrt{x}\ge(1-x)/2`$ yields

```math
I-R_z\succeq \delta_N I,\qquad \delta_N=\frac{s}{2\lambda N+1}
```

on every record, including any subset used to herald success.

### Convert the spread to an operational lower bound

Let $`A_z=J(\mathcal S_{z,a})/d`$ be the normalized-input Choi block for the accepted label $`a`$. Each $`A_z`$ is positive. Put $`A_\theta=\mathbb E[A_z\mid\theta]`$ and $`w_a=\mathrm{Tr}(E_a)/d`$. The ideal block on the maximally entangled data-reference input is $`p_\theta w_a\Pi_\theta`$. Its trace-norm error is bounded by $`\epsilon p_\theta`$, since block projection cannot increase the trace norm of the labelled output. Therefore

```math
\mathrm{Tr}[(I-\Pi_\theta)A_\theta]\le\epsilon p_\theta,\qquad
\mathrm{Tr} A_\theta\ge (w_a-\epsilon)p_\theta .
```

Change the order of averaging over detector angle and program record:

```math
\mathbb E_\theta\mathrm{Tr}[(I-\Pi_\theta)A_\theta]
=\mathbb E_z\mathrm{Tr}[(I-R_z)A_z]
\ge\delta_N\mathbb E_\theta\mathrm{Tr} A_\theta .
```

Cancel $`\mathbb E_\theta p_\theta\gt 0`$. The result is the explicit lower bound

```math
\epsilon \ge \frac{w_a\delta_N}{1+\delta_N}
=\frac{(b_1-b_2)^2}{4d(2\lambda N+1+s)} .
```

This yields the claimed inverse-query order even with a vanishing success probability. The proof compares a worst-case guarantee with a prior over a specific subfamily and does not claim the same lower bound at every basis. See [related work](../references/RELATED_WORK.md#approximate-lifting-at-fixed-noise) for classical simulation and measurement retrieval comparisons.
