#!/usr/bin/env python3
"""Check the rank-one circuit, determinant tensors and a fixed-report fixture."""
from __future__ import annotations

import itertools
import json
import math

import numpy as np

from check_full_channel import TOLERANCE, basis, sign


def check_circuit_and_tensors(d: int, seed: int) -> dict:
    u = basis(d, seed)
    bras = u.conj().T
    singlet = np.zeros((d,) * d, dtype=complex)
    for indices in itertools.permutations(range(d)):
        singlet[indices] = sign(indices) / math.sqrt(math.factorial(d))

    # Project the first d-1 singlet registers in the hidden basis.
    outgoing = singlet
    for axis in range(d - 1):
        outgoing = np.tensordot(bras, outgoing, axes=(1, axis))
        outgoing = np.moveaxis(outgoing, 0, axis)

    chois = np.zeros((d, d * d, d * d), dtype=complex)
    success = np.zeros((d, d), dtype=complex)
    repeated_residual = 0.0
    for reports in itertools.product(range(d), repeat=d - 1):
        output = outgoing[reports]
        if len(set(reports)) != d - 1:
            repeated_residual = max(repeated_residual, float(np.linalg.norm(output)))
            continue
        (missing,) = set(range(d)).difference(reports)
        kraus = np.outer(output, bras[missing])
        vector = kraus.reshape(-1)
        chois[missing] += np.outer(vector, vector.conj())
        success += kraus.conj().T @ kraus

    choi_residual = 0.0
    for label, column in enumerate(u.T):
        projector = np.outer(column, column.conj())
        vector = projector.reshape(-1)
        expected = np.outer(vector, vector.conj()) / d
        choi_residual = max(choi_residual, float(np.linalg.norm(chois[label] - expected)))
    success_residual = float(np.linalg.norm(success - np.eye(d) / d))

    norm_residual = 0.0
    contraction_residual = 0.0
    for port in range(d):
        # Direct coefficients of the unnormalized alternating tensor with a data wire.
        tensor = np.zeros((d,) * (d + 2), dtype=complex)
        for singlet_indices in itertools.permutations(range(d)):
            for data_index in range(d):
                query_indices = list(singlet_indices[:-1])
                query_indices.insert(port, data_index)
                tensor[(*query_indices, singlet_indices[-1], data_index)] = (
                    (-1) ** (d - 1 - port) * sign(singlet_indices)
                )
        squared_norm = float(np.vdot(tensor, tensor).real)
        norm_residual = max(norm_residual, abs(squared_norm - d * math.factorial(d)))
        contracted = tensor
        for axis in range(d):
            contracted = np.tensordot(bras, contracted, axes=(1, axis))
            contracted = np.moveaxis(contracted, 0, axis)
        for reports in itertools.permutations(range(d)):
            selected = u[:, reports[port]]
            expected = sign(reports) * np.linalg.det(bras) * np.outer(selected, selected.conj())
            residual = float(np.linalg.norm(contracted[reports] - expected))
            contraction_residual = max(contraction_residual, residual)

    residuals = {
        "repeated_ancilla_reports": repeated_residual,
        "labelled_choi": choi_residual,
        "input_independent_success": success_residual,
        "coefficient_norm": norm_residual,
        "permutation_contraction": contraction_residual,
    }
    if max(residuals.values()) > TOLERANCE:
        raise AssertionError((d, seed, residuals))
    return {"dimension": d, "seed": seed, "success": 1 / d, "residuals": residuals}


def check_fixed_reports(d: int, seed: int) -> dict:
    bras = basis(d, seed).conj().T
    first = basis(d * d, seed + 1)[:, :d].reshape(d, d, d)
    controls = [basis(d * d, seed + 2 + label)[:, :d].reshape(d, d, d) for label in range(d)]
    final = [basis(d, seed + 2 + d + label) for label in range(d)]
    trace_residual = 0.0
    contraction_residual = 0.0
    for a, b in itertools.product(range(d), repeat=2):
        second = controls[a]
        # Keep both query ports, fix the feedback labels and retain the final output.
        kept = np.einsum("ob,qbm,rmx->rqox", final[b], second, first)
        flat = kept.reshape(-1, d)
        trace_residual = max(trace_residual, float(np.linalg.norm(flat.conj().T @ flat - np.eye(d))))

        # This fixture scales a known final success flag by a report-dependent coin.
        success = (1 + a + b) / (2 * d)
        from_stored_ports = math.sqrt(success) * np.einsum("r,q,rqox->ox", bras[a], bras[b], kept)
        memory = np.tensordot(bras[a], first, axes=(0, 0))
        queried = np.tensordot(second, memory, axes=(2, 0))
        actual = math.sqrt(success) * final[b] @ np.tensordot(bras[b], queried, axes=(0, 0))
        contraction_residual = max(contraction_residual, float(np.linalg.norm(from_stored_ports - actual)))

    residuals = {"fixed_report_trace_preservation": trace_residual, "causal_contraction": contraction_residual}
    if max(residuals.values()) > TOLERANCE:
        raise AssertionError((d, seed, residuals))
    return {"dimension": d, "seed": seed, "residuals": residuals}


def run() -> dict:
    return {
        "status": "pass",
        "tolerance": TOLERANCE,
        "circuit_cases": [check_circuit_and_tensors(d, seed) for d in range(2, 6) for seed in (913, 2026)],
        "adaptive_fixtures": [check_fixed_reports(d, 731) for d in range(2, 5)],
        "scope": "Finite rank-one circuits, determinant coefficient contractions and two-call feedback fixtures.",
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
