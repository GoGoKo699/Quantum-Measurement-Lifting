# Exact parallel success for every rank partition

At the minimum query budget, the previous [rank-oblivious routing filter](construction.md) succeeds with probability $`q=1/(d r_{\max})`$. When the rank partition is supplied, the routing amplitudes need not be orthogonal. Their overlap changes the optimum, without changing the number of detector calls, the state-update target or the reference guarantee.

## Statement

Use the [destructive-call model](model.md) with a nontrivial fixed partition $`r_1,\ldots,r_k`$ of $`d`$, supplied ranks, unknown basis and exactly $`d`$ calls. A parallel processor prepares all query inputs in one known operation on the unknown input and ancillas, applies the $`d`$ ordinary destructive calls, and uses their reports in a known output instrument. It may retain arbitrary coherent memory. Success must have the same coefficient for every label and input, including reference-entangled inputs.

In the $`d`$-dimensional routing-position space let $`\mathbf 1`$ be the all-ones vector, let $`P_1=\mathbf 1\mathbf 1^T/d`$ and $`P_\perp=I-P_1`$. For any fixed string of coarse reports with the specified counts, $`u_a`$ is the indicator vector of the positions reporting $`a`$. Define

```math
\begin{aligned}
G&=\left(1+\frac1d\right)I-P_1,\\
M&=G^{1/2}\left(\sum_a u_a u_a^T\right)G^{1/2},\\
C&=\min_{x,y\ge0}\left\{(d-1)x+y:
xP_\perp+yP_1\succeq M\right\}.
\end{aligned}
```

**Theorem.** The greatest exact success probability of arbitrary parallel processors is $`p_{\rm par}=1/C`$. The optimum depends only on the ranks, not the chosen coarse string. A known nonorthogonal-control preparation and a report-conditioned filter attain it. No inaccessible detector environment is used.

For arbitrary causal processors, including adaptive queries and quantum memory, the following bound holds:

```math
p_{\rm causal}\le
\frac{d}{\sum_a r_a(d-r_a+1)}.
```

This is not asserted to be tight for degenerate partitions. It recovers the [rank-one adaptive optimum](rank-one-success.md) when $`r_a=1`$ for every $`a`$.

The parallel formula is exact at the first possible call count. It does not optimize a larger query budget or the full adaptive class. The rank promise is used in designing the preparation and is not learned from the detector for free.

## Binary ranks: a closed form

For two positive ranks $`r+s=d`$, put

```math
a=\frac{2rs(d+1)}{d^2},\qquad
b=\frac{r^2+s^2}{d^2},\qquad
c=\frac{|r-s|\sqrt{rs(d+1)}}{d^2}.
```

Then the optimum is

```math
\boxed{\displaystyle
p_{\rm par}(r,s)=
\frac{1}{(d-1)a+b+2\sqrt{d-1}\,c}.}
```

If all sectors have equal rank $`r`$ (binary or otherwise), the optimum is $`1/(dr)`$: the original construction is already optimal among arbitrary parallel protocols. In contrast, for ranks $`1,d-1`$ the optimum satisfies $`p_{\rm par}\sim 1/(2d)`$, compared with $`1/[d(d-1)]`$ for the original filter. This is a factor asymptotic to $`d/2`$ at the same minimum budget and with exact degenerate-sector and reference coherence.

| Ranks | Original filter | Optimal parallel success |
|---|---:|---:|
| 1, 1 | 0.500000 | 0.500000 |
| 1, 2 | 0.166667 | 0.200000 |
| 1, 3 | 0.083333 | 0.126150 |
| 2, 2 | 0.125000 | 0.125000 |
| 1, 4 | 0.050000 | 0.093358 |

These are per-attempt probabilities on one supplied unknown input. Failure can consume the input; no repeat on that same input is implied.

## The fixed-history tensor lemma

Keep the source's signed, normalized singlet-routing maps $`W_i:D\to Q_1\cdots Q_d B`$ from the [exact construction](construction.md#known-preparation-and-coherent-routing). For a set of positions $`S`$, write $`W_S=\sum_{i\in S}W_i`$. In a mathematically refined history, let $`A`$ have the barred detector basis vectors as its columns in query-port order. If $`S_a`$ consists of the positions whose coarse report is $`a`$, the cofactor identity gives

```math
(\langle u_{j_1}|\otimes\cdots\otimes\langle u_{j_d}|\otimes I_B)W_{S_a}
=\frac{\det A}{\sqrt{d!}}P_a.
```

Here the ket notation inside the contraction denotes the hidden fine-basis vector, not the routing-space indicator in the definition of $`M`$. The fine history is used only in the proof, not provided to the processor.

Consider a general accepted tensor $`F_{h,a,\ell}:D\to Q_1\cdots Q_d B`$ for fixed coarse history $`h`$, accepted label $`a`$, and resolved known-operation Kraus index $`\ell`$. It is obtained by [storing each query and fixing the controller's reports](rank-one-success.md#fix-the-reports-without-conditioning-the-state), before contracting with the hidden detector bras. For parallel processors this also follows by applying the report-dependent postprocessing to the retained memory while leaving the stored queries untouched.

Exactness puts every contracted Kraus operator on the projector ray by positive Choi rank one. At degree $`d`$ the [determinant division](converse.md#why-a-determinant-factor-is-unavoidable) forces any nonzero contracted matrix to be a constant times the adjugate expression $`\operatorname{adj}(T)E_aT`$, where $`T=U^\dagger`$. This expression has degree one in every row of $`T`$. The actual contraction has row multidegree equal to the fine-index multiplicities. Repeated fine indices therefore cannot contribute. If the coarse counts are the supplied ranks, choose one compatible permutation fine history. Its $`d`$ query rows are algebraically independent variables. The polynomial identity fixes every tensor coefficient, because each monomial with one variable from each row determines a single ordered query index tuple. Comparing with the displayed cofactor contraction fixes

```math
F_{h,a,\ell}=\beta_{h,a,\ell}W_{S_a}
```

for some scalar $`\beta_{h,a,\ell}`$, absorbing the fine permutation sign in that scalar. The tensor is independent of which inaccessible refining labels were used. Its contraction with any compatible distinct fine history is then the same desired projector times the alternating determinant, and its contractions with repeated fine histories vanish. Invalid coarse counts admit no distinct fine history and can be rejected.

Let $`\mathcal H`$ be the coarse histories with the supplied counts and $`t_{h,a}=\sum_\ell|\beta_{h,a,\ell}|^2`$. There are $`d!/\prod_b r_b!`$ such histories and $`\prod_b r_b!`$ distinct fine permutations per coarse history. The basis-independent, input-independent success coefficient for each label is

```math
p=\frac{1}{|\mathcal H|}\sum_{h\in\mathcal H}t_{h,a}.
```

This identity also proves independence of the unknown basis at the threshold, even though the model allowed basis-dependent success. It applies to general causal processing as well as parallel processing.

## Geometry of the partial Choi operators

Write $`w_{ib}`$ for the component of the unnormalized Choi vector of $`W_i`$ obtained by fixing retained output index $`b`$. These vectors live on the query ports and the input-reference space. Their Gram matrix is

```math
\langle w_{ib},w_{jc}\rangle
= G_{ij}\delta_{bc},\qquad
G_{ii}=1,\quad G_{ij}=-\frac1d\quad(i\ne j).
```

For $`i=j`$, the identity wire has $`d`$ possible input indices and fixing $`b`$ leaves $`(d-1)!`$ singlet terms of squared amplitude $`1/d!`$, giving unit norm and orthogonal different $`b`$. For $`i\ne j`$, both identity-wire positions must coincide with the input index. Two nonzero alternating tensors must then contain the same set of all $`d`$ basis indices, so $`b=c`$ and the shared input index differs from $`b`$. The $`(d-1)(d-2)!`$ terms have opposite sign because moving the shared index across the intervening positions combines with the routing signs to make odd parity. This gives $`-1/d`$. In particular $`G`$ is strictly positive with eigenvalue $`1/d`$ on the common direction and $`(d+1)/d`$ on its orthogonal complement.

Let $`R_S=\operatorname{Tr}_B J(W_S\cdot W_S^\dagger)`$. In an orthonormal coordinate system on the span of the $`w_{ib}`$, these vectors can be identified with $`G^{1/2}e_i\otimes e_b`$. Consequently

```math
R_S=G^{1/2}u_Su_S^T G^{1/2}\otimes I_d.
```

The same Gram identity gives $`W_i^\dagger W_j=G_{ij}I_D`$ by the corresponding epsilon contraction leaving the two data indices open. For example, with different wire positions their shared input indices must be equal and, summing over output index, the squared-amplitude terms give $`-1/d`$. Hence the squared Hilbert–Schmidt norm of $`W_S`$ is $`|S|(d-|S|+1)`$.

## Every parallel preprocessor obeys the same bound

Let $`X`$ be the reduced Choi operator on the $`d`$ stored query ports and input reference when the parallel preprocessor's entire retained memory is discarded. Its trace is $`d`$. The postprocessing for a prescribed coarse history $`h`$ is a physical instrument on that memory. Tracing the retained output and all residual memory, complete positivity and trace preservation of the whole instrument give

```math
\sum_a t_{h,a}R_{S_a}\preceq X.
```

Crucially, $`X`$ does not depend on the reports. The accepted part need not equal $`X`$; the additional positive part accounts for failure. No assumption that the preprocessor's general Kraus tensors lie in the singlet-routing span is needed. Compress this inequality onto that span, retaining an upper resource trace bound of $`d`$.

Permuting the query ports acts on $`W_i`$ by permuting $`i`$ and multiplying by the same global alternating sign, as follows directly from their signed singlet definition. It acts transitively on valid coarse strings. Average the compressed inequalities over these permutations, relabelling the strings accordingly. Each label's averaged coefficient is $`p`$, including when the original coefficients were history dependent. The averaged resource operator is invariant under all position permutations.

Next, average conjugations by arbitrary unitaries on the abstract $`b`$ factor in the Gram coordinates. This is a mathematical operation on the inequality, not a new oracle assumption. The required right-hand Choi blocks are tensored with $`I_d`$ and hence are unchanged. The permutation-invariant operator in the remaining position space has constant diagonal and off-diagonal entries, so it has the form $`xP_\perp+yP_1`$, with $`x,y\ge0`$. The trace budget becomes

```math
(d-1)x+y\le1,\qquad xP_\perp+yP_1\succeq pM.
```

For $`p\gt0`$, divide by $`p`$ to obtain $`p\le1/C`$. This argument does not apply to general causal strategies: their preprocessor can act after earlier reports, so a single report-independent $`X`$ need not dominate all final accepted tensors.

## Achieving the parallel optimum

Let $`x,y`$ minimize the defining two-variable problem and set $`X_0=xP_\perp+yP_1`$, so $`(d-1)x+y=C`$. A finite minimizer exists because some large scalar multiple of $`I`$ is feasible and the positive-variable objective bounds each coordinate on a sublevel set. Both eigenvalues are positive for a nontrivial partition: $`M`$ has positive common-direction expectation and a nonzero sector contrast.

Define a real positive control Gram matrix

```math
H=\frac{1}{C}G^{-1/2}X_0G^{-1/2}.
```

Choose $`d`$ linearly independent, generally nonorthogonal, known control vectors $`v_i`$ with this Gram matrix. Prepare the isometry

```math
V=\sum_{i=1}^d|v_i\rangle_C\otimes W_i.
```

From $`W_i^\dagger W_j=G_{ij}I_D`$ and the real matrices above, $`V^\dagger V=\operatorname{Tr}(GH)I_D=I_D`$. This is a deterministic known isometry, not an uncharged heralded preselection. It takes the unknown input and supplied clean ancillas to the query ports, retained output and control register.

After the ordinary destructive calls, reject all strings with invalid counts. For a valid coarse string, take filter bras satisfying

```math
L_a v_i=\frac{1}{\sqrt C}\,\mathbf 1_{i\in S_a}.
```

They exist because the control vectors span the $`d`$-level space. They form a physical accepted instrument: the condition $`\sum_a L_a^\dagger L_a\preceq I`$ is equivalent, by congruence with the matrix of control vectors, to $`H\succeq C^{-1}\sum_a u_a u_a^T`$. This follows from $`X_0\succeq M`$. The remaining positive effect is assigned to failure. The accepted tensor is exactly $`W_{S_a}/\sqrt C`$. As in the original construction, the $`d!`$ distinct fine histories contribute incoherently, each with squared branch coefficient $`1/(Cd!)`$, and the other histories give zero. Thus the accepted CP map is $`P_a\rho P_a/C`$, establishing achievability.

All operations needed to synthesize the preparation and filter are known. The control dimension remains $`d`$, but a generic known isometry can have substantial gate-synthesis cost. One route to realizing the isometry from the old orthogonal-control preparation is a known control contraction that maps the basis to the vectors $`v_i`$, scaled to operator norm at most one. Its success on the data subspace is a constant because $`V^\dagger V=I`$. Deterministic exact amplification using known reflections and suitable phases can therefore be performed **before** any detector call (or the isometry can be synthesized directly). No free successful preparation, additional detector call, input copy, or efficiency claim is needed for the query theorem.

## Evaluating the two-variable optimum

For binary ranks, let $`m=\mathbf 1/\sqrt d`$ and let $`v`$ be the normalized orthogonal contrast of the two sector indicators. On the span of $`v,m`$, the matrix $`M`$ has diagonal entries $`a,b`$ and off-diagonal magnitude $`c`$ defined above. It vanishes on the orthogonal complement. Thus the minimization is exactly

```math
x\ge a,\qquad y\ge b,\qquad (x-a)(y-b)\ge c^2.
```

The arithmetic-geometric mean inequality with weights $`d-1,1`$ gives the stated $`C`$, attained at $`x=a+c/\sqrt{d-1}`$ and $`y=b+\sqrt{d-1}c`$. For equal ranks $`r`$ across $`k`$ sectors, their indicator span contains the common direction and $`k-1`$ orthogonal contrast directions; its indicator outer-product sum equals $`r`$ times the projection onto their span. The two nonzero spectral values are $`r/d`$ on the common direction and $`r(d+1)/d`$ on each contrast direction. Hence $`C=dr`$. For $`r=1,s=d-1`$, the binary formula gives $`C=2d+O(\sqrt d)`$.

For any unequal multi-sector partition one can solve the same two-variable expression, or reduce it to a one-dimensional minimization by a Schur complement. Decompose $`M`$ into its restriction $`A`$ to the orthogonal complement of $`m`$, coupling $`w=P_\perp Mm`$, and scalar $`b=m^TMm`$. The admissible $`x`$ must satisfy $`xI\succeq A`$, with $`w`$ in the range of $`xI-A`$. The least $`y`$ is $`b+w^T(xI-A)^+w`$ (Moore–Penrose inverse). This describes the exact finite-dimensional frontier, not a bound derived from one specific filter.

## A bound for general causal processors

For every valid prescribed coarse history $`h`$, the counterfactual circuit fixes those reports and retains all the query ports. Its total Choi trace is $`d`$, even with intermediate quantum operations and memory. Its resolved accepted tensors are the same fixed-history tensors of the lemma. Thus

```math
\sum_a t_{h,a}\,r_a(d-r_a+1)\le d.
```

Average over valid histories and use the common success identity to obtain the stated adaptive upper bound. This has no shared-preprocessor assumption. For degenerate partitions it need not match the parallel frontier; determining the exact sequential optimum remains open. At all ranks one, it matches the source's rank-one optimal success proof.

## Verification and limitations

The [independent finite check](../verification/check_parallel_rank_success.py) constructs the signed singlet tensors from explicit permutation amplitudes. It checks the Gram identity, the prepared isometry, positivity of each report-conditioned filter and the complete accepted Choi instrument for small complex unknown bases. It independently verifies the binary numbers and the balanced case; finite checks do not prove a general converse. The analytical argument above supplies the arbitrary-parallel exactness claim.

The matched comparison pays all $`d`$ ordinary detector calls and all flags on failure. Both constructions keep reference coherence and use no controlled access to the unknown detector. The improved design uses **known ranks**, whereas the original filter does not need them. The result resolves the sharp parallel yield within ideal known controls, not efficient gate synthesis or the joint noise/dimension/query frontier. See the [prior-work comparison](../references/RELATED_WORK.md) and [resource boundaries](boundaries.md).
