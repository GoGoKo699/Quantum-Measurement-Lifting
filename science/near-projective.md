# The onset of lifting near a projective detector

At the budget where exact projective lifting first becomes possible, a small report error has a linear cost in the best approximate instrument. The original projective filter incurs a square-root cost because it omits the coherence between the large and small eigenspaces of the square-root effect. Weighting its routing amplitudes by the known report model restores that coherence.

## Model and theorem

Fix a nontrivial rank partition $`(r_1,\ldots,r_k)`$ of $`d`$. The detector is memoryless and consumes each quantum input. Its inaccessible projectors $`P_a`$ have the supplied ranks, and the labelled effects are

```math
w_a=\frac{r_a}{d},\qquad
E_a=(1-\nu)P_a+\nu w_a I,\qquad 0\le\nu\lt 1.
```

The number $`\nu`$ is supplied. One realization performs the sharp detector measurement and independently replaces its classical report with probability $`\nu`$ by a sample from $`w`$. The processor sees only the final label. It receives one unknown data input, possibly entangled with a reference, and can use the known operations of the [destructive-call model](model.md#destructive-input-quantum-output-target).

Let $`\mathcal L_P`$ be the canonical labelled instrument with Kraus operator $`B_a=\sqrt{E_a}`$ for label $`a`$. For any accepted labelled completely positive map $`\mathcal S_P`$, put $`p_P=\mathrm{Tr}(J(\mathcal S_P))/d`$. Use the [relative error](approximate-lifting.md#reference-sensitive-error) in the unhalved diamond norm,

```math
\lVert \mathcal S_P-p_P\mathcal L_P\rVert_\diamond\le\epsilon p_P
\quad\text{for every }P,\qquad p_P\gt 0 .
```

When acceptance is input independent, this is the error of a conditional channel. In general it compares linear maps and allows input-dependent acceptance. The construction below gives a positive lower bound on the actual success on every input.

**Theorem.** Hold $`d`$, the rank partition and the worst-case call budget $`N`$ fixed. As $`\nu\downarrow0`$, the minimum worst-case relative error is $`\Theta(1)`$ if $`N\lt d`$ and $`\Theta(\nu)`$ if $`N\ge d`$. The upper construction in the latter case uses only $`d`$ calls and succeeds with probability at least $`(1-\nu)^d/d^2`$ on every input. For $`0\lt \nu\le1/2`$ and $`N\ge1`$, the lower bound is at least $`c_{d,r}\nu/N`$ for a positive constant independent of $`\nu,N`$. Both lower bounds allow arbitrary causal adaptation, memory and arbitrarily rare acceptance. At $`\nu=0`$, the $`d`$-call construction is exact. The theorem fixes the rank partition and does not determine the optimum when $`N`$ increases as $`\nu`$ decreases.

## A report-weighted filter

Prepare the [same singlet and routing isometry](construction.md#known-preparation-and-coherent-routing) as for projective lifting. Put

```math
W_{a r}=\sqrt{(1-\nu)\mathbf1_{\{a=r\}}+\nu w_a}.
```

For the $`d`$ reports $`\mathbf r=(r_1',\ldots,r_d')`$, use the accepted filter bras

```math
L_a=\frac1{\sqrt d}\sum_{j=1}^d W_{a r_j'}\langle j|.
```

This jointly implements all accepted labels with a valid failure outcome. Indeed, the sum of the accepted effects is positive and has trace $`d^{-1}\sum_j\sum_a W_{a r_j'}^2=1`$. Its largest eigenvalue is at most one. The filter uses the supplied ranks and report error but never the unknown basis or the hidden reports.

To compute the accepted map, first condition mathematically on no report being replaced. This component occurs with weight $`(1-\nu)^d`$, independent of the input. In a resolved history of the sharp detector, let $`A`$ be the matrix of barred basis columns as in the [cofactor calculation](construction.md#resolving-the-inaccessible-environment-for-the-proof). The reported label at port $`j`$ is the sector of that column. The square-root effect has eigenvalue $`W_{a r_j'}`$ in the same sector, so

```math
\operatorname{diag}_j(W_{a r_j'})A^{\mathsf T}=A^{\mathsf T} B_a .
```

Multiplying on the left by the cofactor matrix yields $`\det(A)B_a`$. The normalized Kraus operator is $`\det(A)B_a/(d\sqrt{d!})`$. Repeated fine indices give zero, and the $`d!`$ permutations of the basis contribute independent squared Kraus weights. Thus the full accepted labelled map is

```math
\mathcal S_P=p_0\mathcal L_P+\mathcal F_P,\qquad
p_0=\frac{(1-\nu)^d}{d^2},
\qquad
\lVert\mathcal F_P\rVert_\diamond\le 1-(1-\nu)^d .
```

The completely positive remainder $`\mathcal F_P`$ comes from all runs with a replacement. Each such run applies a physical trace-nonincreasing accepted circuit, and the replacement coins are independent of the data and reference. This proves the norm bound. In particular every input has acceptance at least $`p_0`$. If $`f_P=\mathrm{Tr}(J(\mathcal F_P))/d`$, then $`p_P=p_0+f_P`$ and

```math
\frac{\lVert\mathcal S_P-p_P\mathcal L_P\rVert_\diamond}{p_P}
\le \frac{2[1-(1-\nu)^d]}{p_0}.
```

The $`d`$ ordinary calls, known singlet, routing control and final filter are the paid operations of this construction. The filter calculation requires the classical report string and weights and can be compiled as a known instrument on the control. The estimate counts every failed call. It requires no restart on the same data and does not supply an efficient singlet preparation when $`d`$ grows.

### Why the unmodified filter loses a square root

Write $`\mathcal L^0_P`$ for the ideal sharp instrument with Kraus operators $`P_a`$. On a normalized maximally entangled data-reference input, the two labelled outputs have pure Choi blocks of common trace $`w_a`$ and squared ray overlap $`1-\nu+\nu w_a`$. Their trace-norm difference is therefore

```math
2\sum_a w_a\sqrt{\nu(1-w_a)}.
```

This is a diamond-norm lower bound, and the upper bound is $`O_{d,r}(\sqrt{\nu})`$ by bounding the Kraus differences. Running either unmodified projective filter with the noisy detector changes its accepted map from the exact sharp result by $`O_{d,r}(\nu)`$, since the no-replacement component remains the same circuit and all other components have total weight at most $`d\nu`$. Normalizing by its maximally mixed success preserves this order because the sharp success has a positive limit. The unmodified filter hence retains a $`\Theta_{d,r}(\sqrt{\nu})`$ error relative to the noisy target. In the weighted filter, the small eigenvalue enters as an amplitude within each accepted Kraus operator.

## Error below the projective call threshold

Resolve the detector replacement coins and its sharp fine outcome in each slot. Every resolved processor Kraus matrix $`K(\overline U)`$ is still a polynomial of degree at most $`N`$ in the barred basis entries, as in the [arbitrary causal converse](converse.md#each-resolved-call-contributes-one-unknown-bra). The classical report weights only multiply known coefficients. The finite-dimensional representation also covers continuous classical feedback records.

Fix one outcome $`a`$, and let $`\Pi_{a,\nu}(U)`$ denote its normalized square-root Choi-ray projector. On the finite-dimensional function space of matrix polynomial restrictions to $`U(d)`$ of degree at most $`N`$, equipped with Haar $`L^2`$ norm, consider

```math
Q_{a,\nu}(K)=\int_{U(d)}\big\lVert
(I-\Pi_{a,\nu}(U))\operatorname{vec}K(\overline U)
\big\rVert_2^2\,dU.
```

For $`N\lt d`$, this quadratic form has no nonzero kernel for any $`\nu\lt 1`$. If it vanishes, continuity forces pointwise collinearity $`K=cB_a`$. Write $`B_a=\beta I+(\alpha-\beta)P_a`$, where $`\alpha=\sqrt{1-\nu+\nu w_a}`$ and $`\beta=\sqrt{\nu w_a}`$. Since $`\mathrm{Tr}(B_a)\gt 0`$ is constant in $`U`$, $`c=\mathrm{Tr}(K)/\mathrm{Tr}(B_a)`$ is a polynomial of degree at most $`N`$. Then $`K-\beta cI=(\alpha-\beta)cP_a`$ is a polynomial aligned with the projector ray. The [determinant factor argument](converse.md#why-a-determinant-factor-is-unavoidable) forces it to vanish since $`N\lt d`$. As $`\alpha\gt \beta`$ and the rank is positive, this gives $`c=0`$.

The unit sphere in this function space is compact. The minimum of $`Q_{a,\nu}`$ there is bounded below by a positive $`\lambda`$ uniformly on any compact range $`0\le\nu\le\nu_0\lt 1`$, by joint continuity and absence of a kernel. Summing the inequality over the accepted Kraus terms gives a Haar-averaged leakage outside the target ray of at least $`\lambda`$ times the averaged trace of the accepted Choi block. If the relative error is $`\epsilon`$, the normalized accepted Choi block has trace at least $`(w_a-\epsilon)p_P`$ and leakage at most $`\epsilon p_P`$. Thus $`\epsilon\ge w_a\lambda/(1+\lambda)`$ after canceling the average of $`p_P\gt 0`$. Any fixed accepted labelled channel gives a trivial relative upper bound of two.

## Lower bound above the threshold

It suffices to restrict the unknown rotation to a two-dimensional space $`\mathcal W`$ spanned by one fixed vector in sector $`a`$ and another in a distinct sector $`b`$. Write $`\mathbf n\in S^2`$ for the orientation of $`P_a\vert_{\mathcal W}=(I+\mathbf n\cdot\boldsymbol\sigma)/2`$, so $`P_b\vert_{\mathcal W}=(I-\mathbf n\cdot\boldsymbol\sigma)/2`$. The effects on the complement are fixed, with no cross blocks. On $`\mathcal W`$, the effects for $`a,b`$ have scalar parts $`e_j=(1-\nu)/2+\nu w_j`$ and opposite Bloch coefficients $`\pm(1-\nu)/2`$.

### A classical simulation with explicit noise dependence

Put $`w_*=\min(w_a,w_b)`$. Define a known detector for any direction $`\mathbf m`$ by keeping the scalar parts and replacing the Bloch coefficients on $`\mathcal W`$ by $`\pm[(1-\nu)/2+\nu w_*]`$. Keep the other effects and all complement blocks unchanged. The two modified effects remain positive, and their sum is unchanged.

Draw an independent direction $`\mathbf m`$ at each slot from the sphere with density proportional to $`\exp(\kappa\mathbf n\cdot\mathbf m)`$. Its mean direction is $`\mathbb E[\mathbf m]=R(\kappa)\mathbf n`$, where $`R(x)=\coth x-1/x`$ for $`x\gt 0`$ and $`R(0)=0`$. Choose $`\kappa`$ with

```math
R(\kappa)=\eta=\frac{1-\nu}{1-\nu+2\nu w_*}.
```

The function $`R`$ is strictly increasing from zero to one, since its derivative is the variance of the axial direction under this sphere density. Thus the choice exists and is unique for $`0\lt \nu\lt 1`$. The resulting averaged effects equal the supplied noisy detector exactly. This is also equality of destructive channels on arbitrary reference-entangled inputs. The formula for $`R`$ gives $`1-\eta\le1/\kappa`$, so $`\kappa\le(1-\eta)^{-1}`$.

Draw the unknown direction from the uniform prior. For a fixed simulated program record $`z=(\mathbf m_1,\ldots,\mathbf m_N)`$, its posterior is again a sphere density of the same form, with concentration $`t=\kappa\lVert\sum_i\mathbf m_i\rVert\le\kappa N`$. Unused slots can be filled by dummy calls. At fixed record, the processor's accepted map is a positive Choi map independent of the true direction.

### Every record leaves positive Choi-ray spread

The normalized ideal Choi vectors for outcome $`a`$ have real overlap

```math
\frac{\mathrm{Tr}(B_a(\mathbf n)B_a(\mathbf n'))}{r_a}
=1-c(1-\mathbf n\cdot\mathbf n'),\qquad
c=\frac{(\sqrt{1-\nu+\nu w_a}-\sqrt{\nu w_a})^2}{2r_a}.
```

The overlap lies in $`[0,1]`$ by positivity and normalization. For two independent posterior directions, the mean dot product is $`R(t)^2`$. Let $`X`$ be the axial coordinate under that posterior. It has density proportional to $`\exp(tX)`$ on $`[-1,1]`$. Integrating the derivative of $`(1-X^2)e^{tX}`$ gives

```math
R(t)=\frac{t}{2}\mathbb E[1-X^2]\le t(1-R(t)),
\qquad
1-R(t)^2\ge\frac{1}{1+t}.
```

Let $`\Sigma_z`$ be the posterior mean of the normalized ideal ray projectors. The purity $`\mathrm{Tr}(\Sigma_z^2)`$ is the mean squared overlap. Since $`1-u^2\ge1-u`$ for $`u\in[0,1]`$, and $`\lambda_{\max}(\Sigma_z)\le\sqrt{\mathrm{Tr}(\Sigma_z^2)}`$, we get

```math
I-\Sigma_z\succeq \delta_N I,\qquad
\delta_N=\frac{c}{2(1+\kappa N)} .
```

This inequality holds individually for every simulated record. The [positive Choi averaging argument](approximate-lifting.md#convert-the-spread-to-an-operational-lower-bound) applies with this deficit: condition on the record, evaluate leakage for the accepted block chosen by the processor, and average back over the records and directions. As above, the error guarantee bounds the leakage by $`\epsilon p_P`$ and the trace of the accepted block from below by $`(w_a-\epsilon)p_P`$. The cancellation gives $`\epsilon\ge w_a\delta_N/(1+\delta_N)`$. Over $`0\lt \nu\le1/2`$ the coefficient $`c`$ is bounded away from zero for the fixed partition and $`\kappa\le(1-\eta)^{-1}=O_{d,r}(1/\nu)`$. This proves the stated $`\nu/N`$ lower bound without any success floor.

## A two-call qubit with exactly constant success

For the partition $`(1,1)`$, write $`q=\nu/2`$ for the actual bit-flip probability, $`\alpha=\sqrt{1-q}`$, $`\beta=\sqrt q`$, and $`C=1+2\alpha\beta`$. Keep opposite labelled reports. For intended output $`a`$, give weight $`\alpha/\sqrt C`$ to the routing position reporting $`a`$ and $`\beta/\sqrt C`$ to the opposite position. The two accepted bras have summed effect with eigenvalues $`1`$ and $`(1-2\alpha\beta)/C`$, so the filter is physical.

Define $`\mathcal B_a(\rho)=B_a\rho B_a`$ and $`\mathcal F(\rho)=|{-}\rangle\langle{+}|\rho|{+}\rangle\langle{-}|+|{+}\rangle\langle{-}|\rho|{-}\rangle\langle{+}|`$, with $`|\pm\rangle`$ the hidden eigenvectors. The complete accepted map is

```math
\begin{aligned}
\mathcal S_a &= p_0'\mathcal B_a+p_2'\mathcal B_{-a}+\gamma\mathcal F,\\
p_0'&=\frac{(1-q)^2}{2C},&
p_2'&=\frac{q^2}{2C},&
\gamma&=\frac{q(1-q)(\alpha-\beta)^2}{2C}.
\end{aligned}
```

Distinct true outcomes with no flip produce the first term, and a double flip gives the second term. Equal true outcomes can leave opposite reports through one flip and produce the coefficient $`\gamma`$. Therefore the actual success on every input is $`p=p_0'+p_2'+2\gamma`$, tending to $`1/2`$. On eigenstate $`|{+}\rangle`$, the erroneous opposite quantum output has weight $`2\gamma`$. Since the total trace difference is zero, this gives a $`4\gamma`$ lower bound on the unnormalized diamond error. The triangle inequality gives an upper bound of $`4\gamma+2p_2'`$. Consequently this two-call circuit has relative error $`4q+O(q^{3/2})`$. This leading coefficient is for the displayed circuit.

The [worked comparison](../learning/WORKED_EXAMPLE.md#two-calls-close-to-a-sharp-qubit-detector) shows how this circuit differs from the fixed-noise calibration route. The [finite verifier](../verification/README.md) enumerates the observed and hidden records and checks the full Choi maps.
