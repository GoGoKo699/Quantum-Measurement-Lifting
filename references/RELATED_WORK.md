# Related work and attribution

The contribution is the matched exact query onset for producing the canonical Lüders instrument from ordinary destructive PVM calls, including degenerate-sector and reference coherence. The following are task-and-access comparisons, not an exhaustive priority certificate. Primary-source records and the closest statements were rechecked on 7 November 2026 (Singapore time).

## Exact rank-one success at the query threshold

The [success theorem](../science/rank-one-success.md) fixes the greatest exact success probability at the first allowed query budget for rank-one PVMs. Its new step is a trace bound on the accepted tensors after fixing the classical reports in an arbitrary causal processor. The determinant argument for the query onset already controls their polynomial form. At the minimum degree that form also fixes their norm, which lets the counterfactual Choi trace control the success weight.

A. Bisio, G. M. D'Ariano, P. Perinotti and M. Sedlák, *Cloning of a quantum measurement*, Physical Review A **84**, 042330 (2011), [arXiv:1103.5709](https://arxiv.org/abs/1103.5709), [DOI](https://doi.org/10.1103/PhysRevA.84.042330). Section III and Eqs. (7)–(9) use causal combs to optimize the fidelity of a retrieved bipartite POVM. The present target also retains a quantum output, and the exact figure being optimized is the common success weight of all Lüders components. Turoboś, Marcinkowska and Puchała also study exact heralding, but their Definition 7 applies to a stored program and to the classical-output measurement channel of Definition 2. Their one-query success formula concerns a different output map.

Quintino et al. also optimize exact success under different causal constraints, with coherent unitary access and a unitary target. Here the all-causal bound follows from the destructive oracle's labelled row variables. It allows the data to participate in the calls. The parallel saturating circuit uses a singlet to produce the eigenstate associated with the data report, whose required reference map is fixed by a rank-one projector.

## Known-rank parallel threshold yield

The [parallel rank-frontier theorem](../science/parallel-rank-success.md) inherits the destructive-call determinant obstruction and the signed antisymmetric construction. Its additional point is that coarse-sector tensors occupy a nonorthogonal routing span. The reduced Choi operator of a common parallel preprocessor must dominate every report-conditioned success operator. Permutation averaging reduces this constraint to two scalar resources and its bound is attained by a nonorthogonal-control preparation. Binary rank imbalance can therefore improve the optimal parallel yield by a factor of order the input dimension, at fixed exact query threshold.

Bisio et al. (2011) analyze cloning classical-outcome measurements; Lewandowska et al. (2022) evaluate approximate fidelity of retrieved outcome probabilities. Neither target preserves arbitrary quantum data-reference coherence inside a degenerate sector. Quintino et al. (2019) analyze heralded transformations of coherently supplied unknown unitaries, including a general semidefinite optimization framework and distinct parallel and adaptive classes. The positive-operator and symmetry methods here are not claimed new in general; the rank-partition-specific exact instrument frontier and its attaining preparation concern the weaker destructive interface. Khandelwal and Tavakoli (2025) simulate instruments with quantum postmeasurement systems already available, unlike our input detector. These task-and-interface distinctions were rechecked in the cited primary-paper records, not as an exhaustive priority audit.

Within related projects, [Quantum Parity Ancilla Tradeoff](https://github.com/GoGoKo699/Quantum-Parity-Ancilla-Tradeoff) supplies a known parity operator and studies geometrically constrained implementations, while Quantum Detector Memory estimates a scalar contrast and Quantum Tomography Disturbance supplies the Lüders update in its input model. Quantum Orientation Test has ordinary coherent unitary-channel access and an orientation-bit target. None of these supplied access models yields the rank-dependent destructive-call conversion law directly.

## Antisymmetric transformations of unknown unitaries

J. Miyazaki, A. Soeda and M. Murao, *Complex conjugation supermap of unitary quantum maps and its universal implementation protocol*, Physical Review Research **1**, 013007 (2019), [arXiv:1706.03481](https://arxiv.org/abs/1706.03481), [DOI](https://doi.org/10.1103/PhysRevResearch.1.013007).

M. T. Quintino, Q. Dong, A. Shimbo, A. Soeda and M. Murao, *Probabilistic exact universal quantum circuits for transforming unitary operations*, Physical Review A **100**, 062339 (2019), [arXiv:1909.01366](https://arxiv.org/abs/1909.01366), [DOI](https://doi.org/10.1103/PhysRevA.100.062339).

Antisymmetric/exterior-power constructions and degree restrictions for unknown transformations are antecedents, not new general methods here. In the second paper, Section V and Theorem 1 treat complex conjugation with coherent unitary input operations and a threshold of at least dimension minus one. A destructive detector does not supply a chosen basis unitary. Our construction instead contracts inaccessible measurement bras and must preserve an entire possibly degenerate projector on a retained output. Its converse concerns that different output map and destructive access. The additional call count is not claimed novel merely as a changed constant: the operational addition is the conversion between outcome-only and quantum-output interfaces.

## Learning and retrieving classical measurement outcomes

A. Bisio, G. M. D'Ariano, P. Perinotti and M. Sedlak, *Quantum learning algorithms for quantum measurements*, Physics Letters A **375**, 3425–3434 (2011), [arXiv:1103.0480v2](https://arxiv.org/abs/1103.0480v2).

F. Turoboś, L. Marcinkowska and Z. Puchała, *Quantum and Classical Memory for Storage and Retrieval of Quantum Measurements*, [arXiv:2610.36972](https://arxiv.org/abs/2610.36972) (2026).

These questions concern reproducing the outcome channel. The latter paper's Definition 2, Eq. (3), and Definition 7, Eq. (9), make the quantum-to-classical target explicit; Section 8 distinguishes stronger coherent access. Its single-query probability does not supply a Lüders output. The corresponding Choi block is an effect transpose, whereas a Lüders component has the pure Choi matrix built from the vectorized projector. Similar probability formulas do not equate these tasks. Storage timing is also different: our input may participate in the queried circuit rather than arriving only after training.

## Instruments and the value of postmeasurement states

S. Khandelwal and A. Tavakoli, *Simulating quantum instruments with projective measurements and quantum post-processing*, [arXiv:2503.00956v2](https://arxiv.org/html/2503.00956v2) (2025), Section II and Theorems 1–2. Their supplied projective instruments retain postmeasurement quantum states before further processing. This is stronger than the destructive interface supplied here.

Z. Liu, Q. Ye, Z. Cai and J. Eisert, *Exponential speedup in measurement property learning with post-measurement states*, [arXiv:2602.22126v1](https://arxiv.org/abs/2602.22126v1) (2026).

C. Eid and M. T. Quintino, *Post-measurement states are (very) useful for measurement discrimination*, [arXiv:2602.12258v2](https://arxiv.org/abs/2602.12258v2) (2026).

These works establish that supplied postmeasurement-state access has operational value. They motivate the interface distinction but do not establish the exact universal construction from destructive calls. No downstream learning or discrimination speedup is claimed for our low-success conversion after charging all calls.

## General tools used in the proofs

G. Chiribella, G. M. D'Ariano and P. Perinotti, *Theoretical framework for quantum networks*, Physical Review A **80**, 022339 (2009), [arXiv:0904.4483v2](https://arxiv.org/abs/0904.4483v2). Finite-dimensional quantum combs and memory-channel realizations justify representing general finite-slot causal processing by fixed tensors. The [converse](../science/converse.md) then supplies the task-specific polynomial argument.

B. Regula and R. Takagi, *Fundamental limitations on distillation of quantum channel resources*, Nature Communications **12**, 4411 (2021), [DOI](https://doi.org/10.1038/s41467-021-24699-0). Positive-component and CP-order methods underlie general purification restrictions. The [full-rank boundary](../science/boundaries.md) gives a self-contained support comparison for the present target, rather than claiming a new general distillation principle.

The only educational anchor is [Watrous (2018)](../learning/WATROUS_BRIDGE.md). The primary papers above provide attribution and research comparisons, not additional required textbooks. Metadata are retained in [references.bib](references.bib).

## Other repository tasks

[Quantum Detector Memory](https://github.com/GoGoKo699/Quantum-Detector-Memory) concerns calibration information retained through destructive calls. [Quantum Program Composition](https://github.com/GoGoKo699/Quantum-Program-Composition) processes supplied unitary Choi programs. [Quantum Order Distillation](https://github.com/GoGoKo699/Quantum-Order-Distillation) uses coherent ordering of supplied quantum channels. [Canonical Purification Cost](https://github.com/GoGoKo699/Canonical-Purification-Cost) concerns state preparation from sample streams, and [Quantum Conditional Learning](https://github.com/GoGoKo699/Quantum-Conditional-Learning) concerns conditional-state prediction. Their targets and supplied resources differ from the measurement-channel transformation here; shared tools alone establish no transfer or adopted sister relationship.

## Approximate lifting at fixed noise

P. Lewandowska, R. Kukulski, Ł. Pawela and Z. Puchała, *Storage and retrieval of von Neumann measurements*, Physical Review A **106**, 052423 (2022), [arXiv:2204.03029](https://arxiv.org/abs/2204.03029), Theorem 1. They obtain average fidelity $`1-\Theta(N^{-2})`$ for learning the effects of a sharp rank-one measurement. The fidelity compares the retrieved outcome probabilities. Our inverse-query bound applies at fixed full-rank noise and compares the labelled quantum output in diamond norm, including its action on an input entangled with a reference. Bisio et al. and Turoboś et al. likewise use classical-output retrieval targets.

R. Demkowicz-Dobrzański, J. Kołodyński and M. Guţă, *The elusive Heisenberg limit in quantum-enhanced metrology*, Nature Communications **3**, 1063 (2012), [arXiv:1201.3940](https://arxiv.org/abs/1201.3940). Their classical simulation expresses a parameterized channel as a mixture of known channels and bounds information in the resulting records. We use the same principle with a globally exact continuous mixture for a full-rank POVM orbit. Its likelihood yields a spread bound on each individual record. The bound transfers to conditional instrument error because each accepted Choi block is positive even after conditioning on the simulated record.

J. Calsamiglia, B. Gendra, R. Muñoz-Tapia and E. Bagan, *Probabilistic metrology or how some measurement outcomes render ultra-precise estimates*, New Journal of Physics **18**, 103049 (2016), [arXiv:1610.08272](https://arxiv.org/abs/1610.08272). The paper studies the possible gain from abstention in parameter estimation under local dephasing. It illustrates why a bound on average information alone cannot settle a success-conditioned task. Regula and Takagi's resource-weight bounds give general obstructions based on positive components. In this lifting problem, the conditional spread of the specific target rays gives a bound that matches deterministic calibration in query order.

J. S. Lundeen et al., *Tomography of quantum detectors*, Nature Physics **5**, 27–30 (2009), [arXiv:0807.2444](https://arxiv.org/abs/0807.2444). Estimation of effects from known probes is detector tomography. The achievability argument here uses the square-root update of the fitted effects on one retained unknown input. Its guarantee uses first-order cancellation after averaging the physical, compiled instrument over calibration records.

[Quantum Detector Memory](https://github.com/GoGoKo699/Quantum-Detector-Memory) returns a classical estimate of a single contrast parameter when the Pauli family is known. [Quantum Tomography Disturbance](https://github.com/GoGoKo699/Quantum-Tomography-Disturbance) already supplies the instrument and studies learning a state from repeatable specimens. [Quantum Channel Coherentization](https://github.com/GoGoKo699/Quantum-Channel-Coherentization) constructs a Liouville-matrix evolution from ordinary forward calls to an unknown unital quantum channel. These different targets do not give the fixed-noise square-root instrument theorem.

## Lifting near a projective detector

The [near-projective result](../science/near-projective.md) controls the reference-sensitive error as the known report replacement rate tends to zero at fixed dimension and call budget. It reuses the projective routing circuit and the positive Choi averaging argument from the fixed-noise result above. Its additional construction modifies the routing amplitudes to keep the coherence of the noisy square-root update. The complementary lower bounds use the integrated determinant obstruction below the call threshold and a sphere program with explicit noise-dependent concentration at and above it.

The classical simulation principle comes from Demkowicz-Dobrzański, Kołodyński and Guţă. Their local metrological simulation controls Fisher information. The sphere program here exactly reproduces each destructive call over the whole two-dimensional rotation family. Its posterior spread is uniform over records, which gives a lower bound even when the instrument processor selects very rare successful histories. Calsamiglia et al. supply a separate example of why average information bounds need not govern abstention.

Lewandowska et al. study sharp outcome-only retrieval under average fidelity. Khandelwal and Tavakoli start with projective devices that supply their quantum postmeasurement states. The weighted routing question starts from destructive reports and compares the full labelled quantum output in relative diamond norm. The same distinction separates it from scalar contrast learning and Liouville-matrix coherentization.
