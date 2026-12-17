# Verification

Run from the repository root with Python 3.11 or later:

```bash
python -m pip install -r verification/requirements.txt
python verification/run_all.py
```

The pinned numerical dependency is NumPy 2.3.5. The furnishing run used Python 3.13.5. The scripts need no network, external datasets or GPU. Local outputs are written under `verification/output/`, which is ignored by Git. Every command fails with a nonzero exit status when a required check fails; errors are not disabled by Python optimization.

## What is checked

| Script | Evidence | Limits |
|---|---|---|
| `check_cofactor.py` | Cofactor/sector identity over all hidden histories for binary partitions in dimensions two through four; singular witness in dimensions two through six | Finite identities, not a proof of universal divisibility |
| `check_full_channel.py` | 36 physical-circuit cases: two seeded bases, both control normalizations, nine dimension/rank choices | Ideal finite floating-point calculations |
| `check_rank_one_success.py` | Eight rank-one singlet and determinant-tensor cases in dimensions two through five, plus three fixed-report feedback fixtures | Finite contractions and Choi checks |
| `check_parallel_rank_success.py` | Explicit nonorthogonal-control pre-isometries and filters, every nontrivial unordered rank partition in dimensions 2–5, two seeded complex bases, complete accepted Choi maps | Finite PSD and circuit checks, not the general optimality proof |
| `check_approximate_lifting.py` | Three configured qubit circuits, eight averaged calibration channels and 21 posterior spectral comparisons | Finite Choi and posterior checks |
| `check_near_projective.py` | 12 weighted routing cases across four rank partitions, 12 constant-success qubit cases, and 15 sphere-posterior comparisons | Finite Choi and posterior checks |
| `check_repository.py` | Exactly 30 ordered milestones, 12/18 phases, required fields and backward dependencies, local links/anchors, source-math delimiter hygiene and essential files | Does not verify pixels, mathematical truth or external-link availability |
| `run_all.py` | Executes the complete suite and retains JSON/stdout records | No independent expert certification |

The full-channel implementation constructs the routing tensor directly from singlet permutation amplitudes. It does not use the claimed cofactor formula to generate the accepted maps. It checks the isometry, physical failure complement, each refined accepted matrix, repeated-history cancellation, complete Choi matrices and the summed success effect. Rank-two and larger sectors also receive an explicit entangled-reference test.

The rank choices are: dimension two, ranks 1+1 and 2; dimension three, ranks 1+2 and 1+1+1; dimension four, ranks 1+3, 2+2, 1+1+2, 1+1+1+1 and 4. One-outcome cases test the construction's consistency only; the lower-bound theorem excludes them.

The rank-one verifier prepares the singlet from alternating permutation amplitudes and contracts each ancillary detector report. It checks the accepted labelled Choi blocks and the success effect for the circuit that matches the data report to the missing ancillary label. Separately it verifies the coefficient tensor norms and their contractions on every permutation history. For the fixed-report step, it compares physical two-call feedback fixtures with the contractions obtained by preserving both query registers and feeding the same reports to the controller. The [analytic proof](../science/rank-one-success.md) establishes the normalization and converse for arbitrary causal strategies.

The rank-frontier verifier constructs signed singlet tensors directly from alternating amplitudes and checks their partial Choi Gram. It constructs the known-rank optimum of the two-variable PSD problem using a one-dimensional Schur complement, verifies the binary closed form and balanced-rank values, implements the nonorthogonal-control preparation and checks each valid joint filter. It enumerates all distinct hidden histories, all repeated histories up to dimension four, and seeded repeated-history samples in dimension five. It reconstructs the complete labelled Choi blocks and common success effect, and checks the rank-oblivious baseline and causal upper bound. The [parallel theorem](../science/parallel-rank-success.md) establishes the all-parallel converse and all-causal bound analytically.

The numerical tolerance is $`2\times10^{-11}`$. The documented run's largest full-channel Choi residual was below $`5\times10^{-16}`$, and its largest isometry residual was below $`4\times10^{-16}`$. Last-bit values may differ across platforms. Expected output ends with `PASS: all local checks`; this is not an assertion about future runs.

The approximate-lifting script enumerates all triples of binomial calibration counts for two qubit orientations at $`N=36,72,144,288`$. For each triple, it constructs the labelled Choi blocks of the known square-root circuit, including the fallback for a nonphysical estimate. It compares the averaged channel and the target on the normalized maximally entangled input. A separate check integrates the posterior Choi rays on the circle, then verifies their spectral deficit for a range of concentrations. The full theorem uses the analytic diamond bound and the recordwise argument in [approximate lifting](../science/approximate-lifting.md).

The near-projective script reuses the direct singlet routing tensor, enumerates each fine detector history and noisy report, and compares the entire no-replacement Choi map with the square-root target. It checks the accepted filter effect, replacement remainder and success floor. For qubits it also checks the full accepted map, exact input-independent success and the leading small-noise contrast with the unmodified filter. The sphere integrals check the mean direction and ray spread numerically. The [onset proof](../science/near-projective.md) establishes the lower bounds for arbitrary causal processors and the positive floor below the call threshold.

## Analytical review boundary

The general theorem relies on the written cofactor identity, the complete-map positivity argument, finite-slot polynomial dependence, complexification, determinant irreducibility and the singular witness. The full-rank obstruction uses CP order under finitely many oracle slots. Review these in [construction](../science/construction.md), [converse](../science/converse.md) and [boundaries](../science/boundaries.md). The exact parallel frontier additionally uses the general coarse-history tensor lemma, the reduced Choi domination constraint and the signed Gram geometry. Finite matrix tests cannot prove their universal quantifiers.

## Hosted presentation

Local syntax and link checks do not certify GitHub's rendered equations, table layout or navigation behavior. A final hosted review must be tied to the exact integrated commit, compare all rendered mathematics with source, and inspect actual wide and narrow screenshots. Repository content and scientific tests can be complete while that separate review remains pending. Hosted-review evidence belongs to the private completion record, not to a generic passing flag in this guide.
