# Two calls, one retained quantum output

## What the detector withholds

An unknown qubit PVM has two basis vectors $`u_0,u_1`$ and effects $`P_a=|u_a\rangle\langle u_a|`$. A destructive call reports $`a`$ but returns no qubit. Knowing the label does not supply the unknown vector needed to prepare the canonical output. For higher-rank effects, preparing a fixed state after a label would also erase information within the measured sector.

The lifting protocol keeps an output register from the beginning. The desired state does not reappear from the detector's classical wire.

## Match the missing singlet label

Send the data qubit and one half of a singlet to the detector. If the singlet query reports $`1`$, its retained partner is in $`|u_0\rangle`$. If it reports $`0`$, the retained partner is in $`|u_1\rangle`$. Each is equally likely regardless of the basis. Accept opposite reports. For a data label $`a`$, the reference is already in the subnormalized state $`\langle u_a|\rho_{DR}|u_a\rangle_D`$. On acceptance the retained partner supplies the matching quantum state, so the joint map is $`\rho_{DR}\mapsto(P_a\otimes I_R)\rho_{DR}(P_a\otimes I_R)/2`$.

Each attempt costs two queries and consumes the data. The [adaptive converse](../science/rank-one-success.md) rules out a success probability above $`1/2`$ at that budget. In dimension $`d`$, use $`d-1`$ singlet queries and compare their unique missing label to the data report.

## An explicit qubit preparation

Use query qubits $`Q_1,Q_2`$, retained qubit $`B`$ and a two-level control $`C`$. Define the known singlet

```math
|\epsilon_2\rangle=(|01\rangle-|10\rangle)/\sqrt2.
```

For an arbitrary data state $`|\psi\rangle`$, the routing isometry prepares

```math
V|\psi\rangle
=\frac1{\sqrt2}\left(
-|1\rangle_C|\psi\rangle_{Q_1}|\epsilon_2\rangle_{Q_2B}
+|2\rangle_C|\epsilon_2\rangle_{Q_1B}|\psi\rangle_{Q_2}
\right).
```

The labels 1 and 2 name two orthogonal control states. The relative minus sign is part of the known circuit. Both terms contain the data once; the control makes their coherent routing an isometry.

Measure both query qubits destructively. For reports $`(a_1,a_2)`$, set $`R=\max_a n_a`$. When the reports differ, $`R=1`$, and the accepted control bras are the individual position bras associated with the reported outcomes. When reports agree, the valid symmetric control bra has a factor $`1/\sqrt2`$; the corresponding hidden-history amplitude cancels, so this branch never accepts.

## Where the probability comes from

There are four hidden fine histories: $`(0,0),(0,1),(1,0),(1,1)`$. The repeated histories vanish. For either distinct history, the general contraction in [construction](../science/construction.md) gives

```math
K_{\mathbf j,a}=\frac{\det A}{2}P_a,
\qquad |\det A|=1.
```

The two environment histories are summed as maps. Therefore

```math
\mathcal S_{P,a}(\rho)=\frac12P_a\rho P_a,
\qquad
\Pr(\mathrm{success})=\frac12.
```

For input $`|\psi\rangle=\alpha|u_0\rangle+\beta|u_1\rangle`$, accepted labels have unnormalized probabilities $`|\alpha|^2/2`$ and $`|\beta|^2/2`$. Conditioning on success gives the original Born distribution. The fixed-normalization choice $`R=2`$ instead succeeds with probability $`1/4`$.

## Why the degenerate case is a stronger test

Now take dimension four with two rank-two sectors:

```math
P_0=|u_1\rangle\langle u_1|+|u_2\rangle\langle u_2|,
\qquad
P_1=|u_3\rangle\langle u_3|+|u_4\rangle\langle u_4|.
```

The detector still reports one bit. The construction uses four calls, and its count-based filter succeeds with probability $`1/(4\cdot2)=1/8`$. On the data-reference state

```math
|\Psi\rangle_{DR}
=\frac{|u_1\rangle_D|0\rangle_R+|u_2\rangle_D|1\rangle_R}{\sqrt2},
```

accepted outcome 0 returns exactly $`|\Psi\rangle`$ after normalization. A fine-basis measurement followed by forgetting whether it saw $`u_1`$ or $`u_2`$ would instead return a mixture of the two product states. It would reproduce the coarse classical label but destroy the off-diagonal coherence and entanglement. The accepted Kraus matrix being proportional to $`P_0`$, rather than separate rank-one projectors, is therefore essential.

## How the examples fit the theorem

The [converse](../science/converse.md) rules out exact lifting below two calls for the qubit and below four calls for the four-dimensional example, even with adaptive processing. The [rank-one success theorem](../science/rank-one-success.md) makes $`1/2`$ optimal for the qubit at two calls. The $`1/8`$ degenerate-sector success is also optimal among general parallel processors with the known balanced rank partition, by the [rank-frontier theorem](../science/parallel-rank-success.md).

Failure may destroy the unknown data. Fresh-input retries and a guarantee on one irreplaceable input are different tasks. The [resource account](../science/boundaries.md) keeps that distinction explicit.

## Asymmetric rank example

Take dimension three with known ranks 1 and 2, and unknown projectors. For any valid string of three reports, define the two indicator vectors that select the positions with each reported label. Rather than using orthogonal control states, choose known nonorthogonal states whose Gram matrix is obtained from the [parallel rank theorem](../science/parallel-rank-success.md#achieving-the-parallel-optimum).

For the orthogonal-control circuit the larger sector sets the filter normalization, leading to success 1/6. With ranks 1 and 2 the binary frontier gives the following numbers:

```math
a=\frac{16}{9},\quad b=\frac59,\quad
c=\frac{2\sqrt2}{9},\quad
C=2a+b+2\sqrt2c=5.
```

The new accepted filter succeeds with probability 1/5 on every unknown input, returning the correct Lüders component for **both** labels. Neither procedure uses more than three detector calls. The two-variable minimization proves that no parallel processor could achieve a larger probability under the same rank promise. It does not prove that general sequential feedback cannot improve it.

For a larger but still binary detector whose ranks are 1 and d−1, the old success probability is of order $`1/d^2`$; the optimized parallel filter has order $`1/d`$. This improvement concerns complete quantum updates rather than only the probability of identifying one of two labels. A failed attempt can consume the unknown input, whatever rank partition is supplied.

## Binary noisy detector

A qubit detector with effects $`E_\pm=(I\pm\eta \mathbf n\cdot\boldsymbol\sigma)/2`$ has unknown direction $`\mathbf n`$ and fixed $`0\lt \eta\lt 1`$. Prepare the known $`+X`$, $`+Y`$ and $`+Z`$ states. Send each through the detector $`m`$ times and record its signs. The three sample means form a vector $`\widehat{\mathbf b}`$ that estimates $`\eta\mathbf n`$. If its length exceeds one, use $`\widehat{\mathbf b}=\mathbf 0`$ as the fixed fallback. The detector has consumed $`N=3m`$ calibration probes and has never touched the data qubit.

For nonzero $`\widehat{\mathbf b}`$, change the data basis to the eigenbasis of $`\widehat{\mathbf b}\cdot\boldsymbol\sigma`$. On a fresh label ancilla initialized to $`|0\rangle`$, apply $`R_y(2\arccos\sqrt{q_j})`$ controlled by data eigenstate $`j`$, where $`q_0=(1+|\widehat{\mathbf b}|)/2`$ and $`q_1=(1-|\widehat{\mathbf b}|)/2`$. A measurement of the ancilla now gives $`+`$ for label state $`|0\rangle`$ and $`-`$ for $`|1\rangle`$. Undo the basis change on the data. If $`\widehat{\mathbf b}=\mathbf 0`$, use a fair ancilla and leave the data alone. The two Kraus matrices in the data basis are exactly the square roots of the fitted effects.

To see why the noise matters, take $`\mathbf n`$ along $`Z`$ and supply $`(|00\rangle+|11\rangle)/\sqrt 2`$ on the data and reference. The ideal $`+`$ branch produces the unnormalized ket

```math
\frac{1}{\sqrt 2}
\left(\sqrt{\frac{1+\eta}{2}} |00\rangle+
      \sqrt{\frac{1-\eta}{2}} |11\rangle\right).
```

At $`\eta\lt 1`$ this branch retains off-diagonal coherence with the reference. A sharp measurement followed by relabelling would reproduce the same label probabilities while destroying that coherence.

For a reproducible benchmark at $`\eta=0.65`$, the three sign counts have independent binomial laws. The verifier forms the complete labelled Choi matrix for each count triple and averages those matrices over the exact probabilities. For the direction $`(1,2,2)/3`$, the normalized full Choi trace errors are about $`0.183`$, $`0.0813`$, $`0.0447`$ and $`0.0228`$ at $`N=36,72,144,288`$, respectively. This checks the averaged circuit on a data-reference input. The [inverse-query theorem](../science/approximate-lifting.md) compares every input and every direction in diamond norm.

## Two calls close to a sharp qubit detector

Take the unknown projectors to be $`P_+`$, $`P_-`$, and let each reported bit be flipped independently with supplied probability $`q`$. For two opposite reported labels, the old routing filter keeps the port that reports the desired outcome. The adjusted filter combines both positions, using amplitudes $`\sqrt{1-q}`$ and $`\sqrt q`$, scaled together by $`[1+2\sqrt{q(1-q)}]^{-1/2}`$ to keep a physical joint filter. Equal reported labels are rejected.

For a hidden history with two distinct true outcomes and no flip, the $`+`$ branch applies an operator proportional to $`\sqrt{1-q}P_++\sqrt q P_-`$. On a data-reference Bell state aligned with that basis it produces the two coherent amplitudes $`\sqrt{1-q}|{+}\rangle|\overline{+}\rangle`$ and $`\sqrt q|{-}\rangle|\overline{-}\rangle`$, up to a common factor. Keeping only the first amplitude costs order $`\sqrt q`$ in trace norm. The weighted circuit retains both amplitudes. Misreported histories occur with probability of order $`q`$ and give the remaining error.

At $`q=10^{-4}`$, for example, the two-call circuit succeeds on every input with probability about $`0.4902`$. Its unhalved conditional diamond error is between $`3.9196\times 10^{-4}`$ and $`3.9199\times10^{-4}`$ by the [exact accepted map](../science/near-projective.md#a-two-call-qubit-with-exactly-constant-success). The unmodified filter incurs trace error about $`0.0202`$ on the Bell input, already a lower bound on its diamond error. Both procedures use the same two ordinary detector calls and the same input.
