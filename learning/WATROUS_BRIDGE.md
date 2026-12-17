# Watrous-to-project bridge

The sole educational anchor is **John Watrous, *The Theory of Quantum Information* (2018)**. The [author's book page](https://cs.uwaterloo.ca/~watrous/TQI/) supplies chapter manuscripts and errata. Section numbers below were checked against its contents and Chapter 2. The online manuscript is a pre-publication copy; no textbook file is redistributed here.

## Focused reading

| Watrous location | Use in this project | Local bridge |
|---|---|---|
| Sections 1.1.1–1.1.3 | Tensor spaces, positive operators, decompositions and norms | [Model and conventions](../science/model.md) |
| Sections 2.1.2–2.1.3 | Density matrices, reduced states and purification | [Reference-preserving example](WORKED_EXAMPLE.md) |
| Sections 2.2.1–2.2.2, especially Theorem 2.22 | Complete positivity and Choi, Kraus and dilation representations | [Accepted maps](../science/model.md) and [fixed-report normalization](../science/rank-one-success.md#fix-the-reports-without-conditioning-the-state) |
| Sections 2.3.1–2.3.2 | Measurement effects and their channel representation; nondestructive measurements and instruments | [Destructive versus quantum output](WORKED_EXAMPLE.md) |
| Section 3.3.2 | Completely bounded trace norm for comparing the whole labelled quantum output on one reference-entangled input | [Reference-sensitive error](../science/approximate-lifting.md#reference-sensitive-error) |
| Section 7.1, optional | Permutation actions on tensor powers | The alternating-sign state is constructed directly in [construction](../science/construction.md) |

Section 7.1 supplies the permutation-group action. The [construction](../science/construction.md) supplies the particular alternating-sign state and how its phases enter the detector calls.

## Convention dictionary

Watrous writes the adjoint as $`A^*`$. Here it is $`A^\dagger`$; $`\overline A`$ means entrywise conjugation and $`A^T`$ means transpose. A measurement effect denoted $`\mu(a)`$ in the textbook is $`P_a`$ for a PVM or $`E_a`$ for a general POVM here. A textbook instrument component $`\Phi_a`$ becomes the accepted map $`\mathcal S_{P,a}`$, including its success weight.

Our output-first vectorization agrees with the tensor ordering in the textbook's Choi representation:

```math
\mathrm{vec}(A)=\sum_{b,x}A_{bx}|b\rangle|x\rangle,
\qquad
J(A \cdot A^\dagger)=\mathrm{vec}(A)\mathrm{vec}(A)^\dagger.
```

There is no $`1/d`$ normalization in $`J`$. The normalized maximally entangled input would produce $`J/d`$ instead. In particular, a rank-$`r_a`$ projector has vectorization norm squared $`r_a`$, while its one-Kraus map has Choi rank one. Projector rank and Choi rank answer different questions.

## The missing steps, supplied by the project

First, an effect specifies probabilities but not a unique physical instrument. We deliberately choose the canonical Lüders component and demand equality before normalization. This makes reference preservation and input-independent success explicit.

Second, the routing control creates a sum of amplitudes inside each hidden oracle history. The environment histories themselves remain an incoherent Kraus sum. Expanding the known singlet produces cofactors; their cancellation yields the entire projector, not fine-basis dephasing.

Third, Choi positivity makes exactness a branchwise constraint. Destructive oracle bras then make each fine-history matrix polynomial in conjugated unknown-basis entries. The [converse](../science/converse.md) supplies the complexification and determinant-factor argument in full; these algebraic steps are not attributed to Watrous.

The [optimal rank-one success proof](../science/rank-one-success.md) uses two Choi operators. The actual accepted quantum instrument has a pure Choi block for each label. For a prescribed report string, the auxiliary trace-preserving circuit keeps every query register, and its whole Choi trace is the data dimension. After the oracle bras are put back, the determinant identity fixes the norm of each accepted tensor. This lets the second Choi operator bound the success of the first.

In the [general-rank parallel theorem](../science/parallel-rank-success.md), ignore the retained output in that second Choi operator but keep every query and the input reference. The same preprocessing must accommodate every coarse report string, giving a positive-operator domination constraint. Watrous §§2.2.1–2.2.2 supply the Choi/Kraus connection; the signed routing Gram calculation, averaging and two-variable optimization are derived locally. Section 7.1 explains the underlying permutation actions. The attaining control vectors use that Gram geometry instead of ordinary orthogonal routing positions.

The [exact boundaries](../science/boundaries.md) use CP order to compare full-rank destructive channels. The [approximation proof](../science/approximate-lifting.md) instead bounds the positive accepted Choi mass outside the ideal ray. Use Watrous §2.2.2 to convert the accepted map to a Choi operator and §3.3.2 to bound its normalized Choi error by the channel error. The detector simulation, conditional ray bound and averaging argument are developed in the project.

For [near-projective lifting](../science/near-projective.md), compare the square-root Kraus operator with the sharp projector on a data-reference input. The small eigenvalue of the noisy effect appears as a square-root amplitude in the Choi vector. A filter that retains this amplitude reduces the error order. The same Choi convention converts the remaining orientation spread into a converse even after heralding.

Use the [milestone map](MILESTONES.md) to connect these bridges, rather than reading the book cover to cover.
