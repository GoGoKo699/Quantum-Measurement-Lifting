# Quantum Measurement Lifting

**How many uses of a destructive detector are needed to recover a measurement's quantum state update?**

An unknown projective measurement on a $`d`$-dimensional system consumes its input and returns a classical label. This project constructs its canonical Lüders instrument: on a heralded success, outcome $`a`$ applies the full projector $`P_a`$ to the data, preserving coherence within degenerate eigenspaces and correlations with a reference.

## Main result

For every nontrivial fixed rank partition, the exact universal query threshold is

```math
N_{\min}=d.
```

The lower bound allows arbitrary causal adaptation and quantum memory. A parallel construction with $`d`$ ordinary destructive calls attains

```math
\mathcal S_{P,a}(\rho)=p(P)P_a\rho P_a,
\qquad
p(P)=\frac{1}{d r_{\max}(P)},
```

where $`r_{\max}(P)`$ is the largest projector rank. The protocol needs neither the unknown basis nor the ranks. A fixed-normalization version gives the same coefficient $`1/d^2`$ for every rank partition.

For rank-one measurements, **the greatest exact success probability with $`d`$ calls is $`1/d`$**. The [matching converse](science/rank-one-success.md) covers arbitrary causal adaptation. An optimal parallel circuit measures the data, measures $`d-1`$ singlet registers and accepts when the data report matches the missing singlet label. The last singlet register supplies the quantum output.

For **known degenerate ranks**, the [exact parallel success frontier](science/parallel-rank-success.md) optimizes the routing preparation itself as well as the final filter. At binary ranks 1 and d−1 the probability improves from $`1/[d(d-1)]`$ to asymptotically $`1/(2d)`$, with the same d calls and exact reference-sensitive quantum output. Balanced partitions have no parallel improvement over the original filter. The new converse optimizes all parallel processors; the full adaptive optimum for degenerate ranks remains open.

| Question | Supported result | Full account |
|---|---|---|
| Can classical-output access supply the quantum update? | An antisymmetric state and coherent routing give an exact heralded instrument | [Construction](science/construction.md) |
| Can adaptation use fewer calls? | No nonzero exact universal success below the dimension threshold, even for binary measurements | [Converse](science/converse.md) |
| Can adaptation increase the rank-one success probability at the threshold? | The optimum is $`1/d`$ with $`d`$ calls | [Optimal rank-one success](science/rank-one-success.md) |
| How does degeneracy change the optimal success? | Exact rank-dependent parallel optimum; factor of order d gain for one small and one large sector, plus an adaptive upper bound | [Parallel rank frontier](science/parallel-rank-success.md) |
| What changes for full-rank effects? | Varying canonical update rays cannot be lifted exactly by any finite-call processor | [Exactness boundary](science/boundaries.md) |
| How well can we approximate the update of a noisy detector? | At fixed full-rank noise the worst-case diamond error is $`\Theta(1/N)`$, even allowing arbitrarily rare heralding | [Approximate lifting](science/approximate-lifting.md) |
| How does small report noise change the query threshold? | At fixed dimension and call budget the error has a positive floor below $`d`$ calls. A weighted filter gives the optimal linear order in the report replacement rate from $`d`$ calls onward. | [Near-projective onset](science/near-projective.md) |
| What is preserved inside a degenerate sector? | The complete projected state, rather than fine-basis dephasing | [Worked examples](learning/WORKED_EXAMPLE.md) |

The supplied detector need not physically use the Lüders update. The target is the canonical instrument determined by its effects, not reconstruction of inaccessible internal back-action.

## Lift a full-rank detector

Use $`N`$ calls to the detector on known probe states. Reconstruct its effects from the outcome frequencies, then implement their square-root instrument with a known unitary and a measured label ancilla. The unknown input stays untouched during calibration. The compiled circuit returns a label and quantum output on every run. Averaging over the calibration record gives a reference-sensitive error of order $`1/N`$ for fixed dimension and a positive spectral margin. On a fixed full-rank unitary orbit with a nonscalar effect, the matching converse applies even to adaptive processors with quantum memory and vanishing success probability. See the [qubit circuit and example](learning/WORKED_EXAMPLE.md#binary-noisy-detector).

Close to a projective detector, suppose each report is independently replaced with known probability $`\nu`$ by a label drawn according to the supplied rank fractions. Weight the existing singlet routing filter by the square roots of those known report probabilities. The $`d`$-call circuit has a positive success floor and error of order $`\nu`$ for every fixed rank partition. The unmodified filter has error of order $`\sqrt{\nu}`$. A two-call qubit circuit has exactly input-independent success approaching $`1/2`$. See the [onset theorem](science/near-projective.md) and [two-call example](learning/WORKED_EXAMPLE.md#two-calls-close-to-a-sharp-qubit-detector).

## Read and learn

The [scientific overview](science/README.md) connects the model, construction, converse and physical limitations. Specialists can start at the [exact theorem and conventions](science/model.md). The [related-work comparison](references/RELATED_WORK.md) separates this transformation from unitary conjugation, measurement learning and instrument simulation.

The single educational anchor is **John Watrous, *The Theory of Quantum Information* (2018)**. Start with the [learning guide](learning/README.md) and [worked experiment](learning/WORKED_EXAMPLE.md), then use the [Watrous bridge](learning/WATROUS_BRIDGE.md) and [30-milestone map](learning/MILESTONES.md). The map has 12 background milestones and 18 research milestones. Its understanding targets are common to all readers.

The [LLM reading guide](llms.txt) points to the same authoritative accounts.

## Reproduce the checks

With Python 3.11 or later, run from the repository root:

```bash
python -m pip install -r verification/requirements.txt
python verification/run_all.py
```

The [verification guide](verification/README.md) explains the finite checks. The suite tests routing, hidden histories and complete Choi maps. It checks the optimal rank-one circuit, determinant tensors, fixed-report trace normalization, and the rank-dependent nonorthogonal-control preparation and physical filters in small dimensions. It also enumerates noisy qubit calibration and routing records, and checks posterior spectral bounds for the fixed-noise and near-projective converses.

## Scope

The exact onset uses ideal memoryless PVMs, known quantum controls and a singlet. For $`d=2^n`$, the query count is exponential in the number of input qubits and the optimal rank-one success probability at that budget is $`2^{-n}`$. A failed attempt can consume the input. At the threshold the known-rank parallel optimum is established for every nontrivial partition. The exact adaptive optimum for degenerate measurements, success above the threshold, efficient known-gate synthesis and the joint scaling when dimension, noise and call budget vary remain open.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
