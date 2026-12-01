#!/usr/bin/env python3
"""Check the noisy routing circuit and the sphere-posterior calculation."""
from __future__ import annotations

from itertools import product
import json

import numpy as np

from check_approximate_lifting import PAULIS
from check_full_channel import TOLERANCE, basis, hidden_history_tensor, routing_isometry


def choi(matrix: np.ndarray) -> np.ndarray:
    vector = matrix.reshape(-1)
    return np.outer(vector, vector.conj())


def success_transpose(blocks: np.ndarray, dimension: int) -> np.ndarray:
    return np.trace(blocks.sum(axis=0).reshape((dimension,) * 4), axis1=0, axis2=2)


def max_residual(left: np.ndarray, right: np.ndarray) -> float:
    return float(np.max(np.abs(left - right)))


def check_weighted_filter(ranks: tuple[int, ...], noise: float, seed: int) -> dict:
    dimension = sum(ranks)
    sectors = len(ranks)
    labels = np.repeat(np.arange(sectors), ranks)
    unknown_basis = basis(dimension, seed)
    amplitudes = hidden_history_tensor(routing_isometry(dimension), unknown_basis)
    confusion = (1 - noise) * np.eye(sectors) + noise * np.asarray(ranks) / dimension
    weights = np.sqrt(confusion.T / dimension)
    reports = [np.asarray(report) for report in product(range(sectors), repeat=dimension)]
    filters = [weights[:, report] for report in reports]
    minimum_failure = min(float(np.linalg.eigvalsh(np.eye(dimension) - rows.T @ rows).min())
                          for rows in filters)

    accepted = np.zeros((sectors, dimension**2, dimension**2), dtype=complex)
    no_replacement = np.zeros_like(accepted)
    for history in product(range(dimension), repeat=dimension):
        actual_reports = labels[list(history)]
        routing = amplitudes[(slice(None), *history)]
        for report, rows in zip(reports, filters, strict=True):
            report_probability = float(np.prod(confusion[actual_reports, report]))
            if report_probability == 0:
                continue
            matrices = np.einsum("ap,pij->aij", rows, routing)
            blocks = np.array([choi(matrix) for matrix in matrices])
            accepted += report_probability * blocks
            if np.array_equal(report, actual_reports):
                no_replacement += (1 - noise)**dimension * blocks

    target = np.array([
        choi((unknown_basis * np.sqrt(confusion[labels, a])) @ unknown_basis.conj().T)
        for a in range(sectors)
    ])
    probability_floor = (1 - noise)**dimension / dimension**2
    choi_residual = max_residual(no_replacement, probability_floor * target)
    remainder = accepted - no_replacement
    min_cp_eigenvalue = min(float(np.linalg.eigvalsh(block).min()) for block in remainder)
    max_remainder = float(np.linalg.eigvalsh(success_transpose(remainder, dimension)).max())
    min_success = float(np.linalg.eigvalsh(success_transpose(accepted, dimension)).min())
    cap = 1 - (1 - noise)**dimension
    if (choi_residual > TOLERANCE or min(min_cp_eigenvalue, minimum_failure) < -TOLERANCE
            or max_remainder > cap + TOLERANCE or min_success < probability_floor - TOLERANCE):
        raise AssertionError((ranks, noise, choi_residual, min_cp_eigenvalue, minimum_failure,
                              max_remainder, min_success))
    return {"ranks": ranks, "noise": noise, "seed": seed,
            "no_replacement_choi_residual": choi_residual, "min_failure_eigenvalue": minimum_failure,
            "min_remainder_choi_eigenvalue": min_cp_eigenvalue, "max_remainder_trace": max_remainder,
            "max_remainder_trace_bound": cap, "min_success": min_success,
            "min_success_bound": probability_floor}


def check_qubit(flip: float, seed: int) -> dict:
    unknown_basis = basis(2, seed)
    contractions = hidden_history_tensor(routing_isometry(2), unknown_basis)
    alpha, beta = np.sqrt([1 - flip, flip])
    normalizer = 1 + 2 * alpha * beta
    accepted = np.zeros((2, 4, 4), dtype=complex)
    unmodified = np.zeros_like(accepted)
    for history in product(range(2), repeat=2):
        routing = contractions[(slice(None), *history)]
        for report in [(0, 1), (1, 0)]:
            flips = sum(actual != reported for actual, reported in zip(history, report, strict=True))
            weight = flip**flips * (1 - flip)**(2 - flips)
            rows = np.where(np.arange(2)[:, None] == report, alpha, beta) / np.sqrt(normalizer)
            for a in range(2):
                accepted[a] += weight * choi(np.einsum("p,pij->ij", rows[a], routing))
                unmodified[a] += weight * choi(routing[report.index(a)])

    plus, minus = unknown_basis.T
    projectors = [np.outer(state, state.conj()) for state in (plus, minus)]
    target = np.array([choi(alpha * projectors[a] + beta * projectors[1 - a]) for a in range(2)])
    off_diagonal = np.outer(minus, plus.conj())
    transfer = choi(off_diagonal) + choi(off_diagonal.conj().T)
    p0 = (1 - flip)**2 / (2 * normalizer)
    p2 = flip**2 / (2 * normalizer)
    gamma = flip * (1 - flip) * (alpha - beta)**2 / (2 * normalizer)
    expected = p0 * target + p2 * target[::-1] + gamma * transfer
    success = p0 + p2 + 2 * gamma
    map_residual = max_residual(accepted, expected)
    success_residual = max_residual(success_transpose(accepted, 2), success * np.eye(2))
    error = accepted - success * target
    erroneous_trace = np.vdot(off_diagonal.ravel(), error.sum(axis=0) @ off_diagonal.ravel())
    sharp = np.array([choi(projector) for projector in projectors])
    sharp_comparator_error = float(np.abs(np.linalg.eigvalsh(sharp - target)).sum() / 2)
    original_success = np.trace(unmodified.sum(axis=0)).real / 2
    original_comparator_error = float(
        np.abs(np.linalg.eigvalsh(unmodified / original_success - target)).sum() / 2
    )
    choi_error = float(np.abs(np.linalg.eigvalsh(error)).sum() / (2 * success))
    if (max(map_residual, success_residual, abs(erroneous_trace - 2 * gamma),
            abs(sharp_comparator_error - 2 * beta)) > TOLERANCE
            or choi_error > (4 * gamma + 2 * p2) / success + TOLERANCE):
        raise AssertionError((flip, seed, map_residual, success_residual, erroneous_trace,
                              sharp_comparator_error, choi_error))
    return {"flip": flip, "seed": seed, "success": success, "choi_residual": map_residual,
            "success_effect_residual": success_residual, "choi_input_error": choi_error,
            "diamond_error_lower_bound": 4 * gamma / success,
            "diamond_error_upper_bound": (4 * gamma + 2 * p2) / success,
            "unmodified_choi_input_error": original_comparator_error,
            "sharp_comparator_choi_input_error": sharp_comparator_error}


def check_sphere_posterior() -> dict:
    axial, axial_weights = np.polynomial.legendre.leggauss(160)
    angle = 2 * np.pi * np.arange(8) / 8
    ring_radius = np.sqrt(1 - axial**2)
    directions = np.stack((ring_radius[:, None] * np.cos(angle),
                           ring_radius[:, None] * np.sin(angle),
                           np.broadcast_to(axial[:, None], (len(axial), len(angle)))), axis=-1)
    spin = np.einsum("lmi,ijk->lmjk", directions, PAULIS)
    cases = []
    for noise in (0.0001, 0.04, 0.5):
        alpha, beta = np.sqrt([1 - noise / 2, noise / 2])
        vectors = ((alpha + beta) / 2 * np.eye(2) + (alpha - beta) / 2 * spin).reshape(
            len(axial), len(angle), 4
        )
        overlap_coefficient = (alpha - beta)**2 / 2
        for concentration in (0.0, 0.01, 1.0, 30.0, 1000.0):
            weights = axial_weights * np.exp(concentration * (axial - 1))
            weights /= weights.sum()
            posterior = np.einsum("l,lmi,lmj->ij", weights, vectors, vectors.conj()) / len(angle)
            deficit = 1 - float(np.linalg.eigvalsh(posterior).max())
            proved_deficit = overlap_coefficient / (2 * (1 + concentration))
            expected_mean = (1 / np.tanh(concentration) - 1 / concentration
                             if concentration > 0 else 0.0)
            mean_residual = float(abs(weights @ axial - expected_mean))
            if deficit + TOLERANCE < proved_deficit or mean_residual > TOLERANCE:
                raise AssertionError((noise, concentration, deficit, proved_deficit, mean_residual))
            cases.append({"noise": noise, "concentration": concentration,
                          "ray_deficit": deficit, "proved_deficit": proved_deficit,
                          "axial_mean_residual": mean_residual})
    return {"cases": cases, "min_deficit_over_bound": min(
        case["ray_deficit"] / case["proved_deficit"] for case in cases
    )}


def run() -> dict:
    weighted_cases = [check_weighted_filter(ranks, noise, 731)
                      for ranks in [(1, 1), (1, 2), (2, 2), (1, 1, 2)]
                      for noise in (0.0, 0.013, 0.12)]
    qubit_cases = [check_qubit(flip, seed) for seed in (731, 2026)
                   for flip in (0.0, 1e-5, 1e-4, 1e-3, 1e-2, 0.1)]
    for cases in (qubit_cases[:6], qubit_cases[6:]):
        smallest_noise = cases[1]
        flip = smallest_noise["flip"]
        if not (3.9 < smallest_noise["diamond_error_lower_bound"] / flip < 4.1
                and 1.9 < smallest_noise["unmodified_choi_input_error"] / np.sqrt(flip) < 2.1):
            raise AssertionError(("small-noise comparison", smallest_noise))
    return {"status": "pass", "weighted_filters": weighted_cases, "two_call_qubits": qubit_cases,
            "sphere_posterior": check_sphere_posterior()}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
