# Optimal success at the rank-one query threshold

For an unknown rank-one projective measurement on a system of dimension $`d\ge 2`$, the greatest exact success probability with at most $`d`$ destructive calls is $`1/d`$. The upper bound holds even with arbitrary causal adaptation and quantum memory. A parallel circuit attains it using a singlet and a comparison of classical reports.

The [operational model](model.md) supplies an arbitrary, possibly reference-entangled data input and only the detector's classical report on each consumed query. The accepted output comprises a label and a retained quantum register. Each accepted component is $`p(P)P_a\rho P_a`$, with the same coefficient for all labels and all inputs. The proof bounds $`p(P)`$ even when the model allows it to depend on the unknown PVM.

## Prepare the eigenstate indicated by the data report

Send the data register directly to the detector. In parallel, prepare the normalized $`d`$-qudit [singlet](construction.md#known-preparation-and-coherent-routing), query all but its last register $`B`$, and retain $`B`$. The ancillary reports are distinct because the singlet is antisymmetric. If they omit label $`j`$, projecting the queried registers leaves $`B`$ in $`|u_j\rangle`$ up to phase. Each permutation of the hidden basis in the singlet contributes the same squared amplitude $`1/d!`$. Thus the unique missing label is uniform, independently of the data report.

Accept when the data label $`a`$ equals the missing label. On a joint input $`\rho_{DR}`$, the unnormalized accepted output of label $`a`$ is

```math
\frac{1}{d}|u_a\rangle\langle u_a|_B\otimes
\langle u_a|\rho_{DR}|u_a\rangle_D
=\frac{1}{d}(P_a\otimes I_R)\rho_{DR}(P_a\otimes I_R),
```

where the right side identifies the output register with the original data space. Summing over labels gives success $`1/d`$ on every input. The entire attempt uses exactly $`d`$ detector calls and consumes the data even on failure. The circuit needs no basis knowledge or coherent data routing. For degenerate sectors, direct measurement followed by eigenstate preparation cannot preserve all within-sector data and reference coherences. The [coherent routing construction](construction.md) supplies that general-rank capability.

## Fix the reports without conditioning the state

Consider any causal protocol using at most $`d`$ calls. Pad unused slots with dummy calls whose outcomes are ignored. For each prescribed string of reports $`h=(h_1,\ldots,h_d)`$, replace each destructive call by sending its query register $`Q_i`$ to untouched storage and substituting the fixed report $`h_i`$ in the controller. Retain all query registers and the final quantum output $`B`$. Include success and failure flags. This gives a known trace-preserving circuit from the data register to the stored queries, output and flags for each separately prescribed string. Fixing reports in the controller imposes no postselection on the state.

For a Kraus operator $`F_{h,a,k}`$ of this circuit's accepted label $`a`$, contract the stored registers with the rank-one detector bras. The resulting matrix from data to output is

```math
K_{h,a,k}(T)=
(\langle u_{h_1}|\otimes\cdots\otimes\langle u_{h_d}|\otimes I_B)
F_{h,a,k},
\qquad T=U^\dagger.
```

These are Kraus matrices of the actual processor with report string $`h`$. With the classical controls fixed, each bra acts on a register that never enters a later controlled operation, so it can be contracted after all the known operations. Summing the squared Hilbert–Schmidt norms of the successful operators of the trace-preserving circuit gives

```math
\sum_{a,k}\|F_{h,a,k}\|_{\mathrm{HS}}^2\le d.
```

This is the trace of the accepted part of its unnormalized Choi matrix. The full Choi trace is $`d`$ regardless of the sizes of the stored query registers, output and memory. The inequality is separate for each prescribed $`h`$. The finite-slot [representation](converse.md#each-resolved-call-contributes-one-unknown-bra) justifies taking finite Kraus tensors even if an implementation uses continuous internal records.

## At the threshold, the determinant fixes every accepted tensor

Use the polynomial variable $`T`$ with its rows in labelled basis order. Choi positivity puts every $`K_{h,a,k}`$ on the target projector ray on the unitary group. The [divisibility argument](converse.md#why-a-determinant-factor-is-unavoidable) then makes its degree-$`d`$ scalar a constant times $`\det(T)`$. Writing $`E_a=|a\rangle\langle a|`$, the complexified matrix identity is

```math
K_{h,a,k}(T)=c_{h,a,k}\,\mathrm{adj}(T) E_a T.
```

For each row $`j`$, the contraction defining $`K_{h,a,k}`$ has degree equal to the number of occurrences of $`j`$ in $`h`$. On the right, column $`a`$ of $`\mathrm{adj}(T)`$ contains cofactors that omit row $`a`$, and $`E_aT`$ supplies row $`a`$. The product has degree one in each row. Therefore $`c_{h,a,k}=0`$ unless $`h`$ is a permutation of all labels. Repeated strings contribute zero to the accepted instrument.

For a permutation string, the rows in the contraction are independent polynomial variables. The coefficient of each product of one entry per row is exactly one entry of $`F_{h,a,k}`$, with the query axes permuted into the report order. Thus the matrix polynomial determines the full tensor. Expanding the cofactors identifies it, up to the chosen permutation sign, as $`c_{h,a,k}`$ times an identity wire from the data to the port that reports $`a`$, tensored with the unnormalized alternating state on the other query ports and $`B`$. The latter has $`d!`$ mutually orthogonal unit-amplitude terms. The identity has squared Hilbert–Schmidt norm $`d`$, hence

```math
\|F_{h,a,k}\|_{\mathrm{HS}}^2=d\,d!\,|c_{h,a,k}|^2.
```

The trace bound gives $`\sum_{a,k}|c_{h,a,k}|^2\le 1/d!`$ for each permutation string. For unitary $`T`$, the contracted Kraus matrix is $`c_{h,a,k}\det(T)P_a`$ with $`|\det(T)|=1`$. Its squared scalar enters the accepted CP map as a probability. Summing over the $`d!`$ permissible histories and over all $`d`$ output labels gives

```math
d\,p(P)=\sum_{h,a,k}|c_{h,a,k}|^2\le 1,
\qquad p(P)\le\frac1d.
```

This proves that adaptive control cannot raise the exact yield at the first available query budget. The bound concerns rank-one projective measurements with at most $`d`$ calls. For supplied degenerate ranks, the [parallel rank theorem](parallel-rank-success.md) gives the exact parallel yield and a causal upper bound. The exact general adaptive yield for degenerate partitions and the yield above the threshold remain open here.
