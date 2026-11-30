#!/usr/bin/env python3
"""Check averaged qubit calibration and the posterior Choi-ray bound."""
from __future__ import annotations

import json
from math import comb

import numpy as np


PAULIS = np.array(
    [[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def square_root_coefficients(bloch: np.ndarray) -> np.ndarray:
    """Return Pauli coefficients for the positive square root of the plus effect."""
    radius = np.linalg.norm(bloch, axis=-1)
    physical = radius <= 1
    bloch = np.where(physical[..., None], bloch, 0)
    radius = np.where(physical, radius, 0)
    upper = np.sqrt((1 + radius) / 2)
    lower = np.sqrt((1 - radius) / 2)
    scalar = (upper + lower) / 2
    vector = bloch / (2 * (upper + lower))[..., None]
    return np.concatenate((scalar[..., None], vector), axis=-1)


def check_configured_circuit() -> int:
    identity = np.eye(2)
    count = 0
    for bloch in [np.zeros(3), np.array([0.4, 0.2, 0.3]), np.array([0., 0., 1.])]:
        generator = np.einsum("i,ijk->jk", bloch, PAULIS)
        eigenvalues, basis = np.linalg.eigh(generator)
        probabilities = (1 + eigenvalues) / 2
        # The two ancilla outcomes of the eigenstate-controlled Ry rotations.
        plus = (basis * np.cos(np.arccos(np.sqrt(probabilities)))) @ basis.conj().T
        minus = (basis * np.sin(np.arccos(np.sqrt(probabilities)))) @ basis.conj().T
        coeffs = square_root_coefficients(bloch)
        fitted = coeffs[0] * identity + np.einsum("i,ijk->jk", coeffs[1:], PAULIS)
        require(np.allclose(plus, fitted, atol=1e-13, rtol=0), "plus circuit")
        require(np.allclose(plus @ plus, (identity + generator) / 2, atol=1e-13, rtol=0),
                "plus effect")
        require(np.allclose(minus @ minus, (identity - generator) / 2, atol=1e-13, rtol=0),
                "minus effect")
        count += 1
    return count


def check_calibration() -> list[dict]:
    sharpness = 0.65
    cases = []
    for direction in [np.array([1., 0., 0.]), np.array([1., 2., 2.]) / 3]:
        angle_cases = []
        bloch = sharpness * direction
        target_coeffs = square_root_coefficients(bloch)
        target_plus = 2 * np.outer(target_coeffs, target_coeffs)
        for shots in [12, 24, 48, 96]:
            queries = 3 * shots
            support = 2 * np.arange(shots + 1) / shots - 1
            count_weights = []
            for coordinate in bloch:
                plus = (1 + coordinate) / 2
                count_weights.append(
                    np.array([comb(shots, k) * plus**k * (1 - plus)**(shots - k)
                              for k in range(shots + 1)])
                )
            weights_yz = np.outer(*count_weights[1:]).ravel()
            points_yz = np.stack(np.meshgrid(support, support, indexing="ij"), axis=-1)
            grid = np.empty((shots + 1, shots + 1, 3))
            grid[..., 1:] = points_yz
            actual_plus = np.zeros((4, 4))
            for sign_mean, weight_x in zip(support, count_weights[0], strict=True):
                grid[..., 0] = sign_mean
                fitted = square_root_coefficients(grid).reshape(-1, 4)
                actual_plus += 2 * weight_x * (fitted.T * weights_yz) @ fitted
            # Our coefficient basis is Pauli/sqrt(2), so each matrix above is an
            # unnormalized Choi block. The minus block is unitarily similar.
            # Its equal contribution to the full trace distance cancels the d=2 divisor.
            require(np.isclose(np.trace(actual_plus), 1.0, atol=1e-12, rtol=0),
                    "calibrated branch trace")
            error = float(np.abs(np.linalg.eigvalsh(actual_plus - target_plus)).sum())
            require(5.7 < queries * error < 6.7, f"unexpected finite Choi error at N={queries}")
            angle_cases.append({"calls": queries, "normalized_full_choi_trace_error": error})
        cases.append({"direction": direction.tolist(), "sharpness": sharpness, "points": angle_cases})
    return cases


def check_posterior_spread() -> dict:
    angles = 2 * np.pi * np.arange(1 << 14) / (1 << 14)
    phases = np.exp(1j * angles)
    harmonic_rows = np.array([phases, np.ones_like(phases), phases.conj()])
    smallest_slack_ratio = float("inf")
    cases = 0
    for concentration in [0., 0.01, 0.2, 1., 10., 100., 1000.]:
        weights = np.exp(concentration * (np.cos(angles - 0.28) - 1))
        weights /= weights.sum()
        for strength in [0.01, 0.1, 0.25]:
            amplitudes = np.sqrt([strength, 1 - 2 * strength, strength])
            rays = amplitudes[:, None] * harmonic_rows
            posterior = (rays * weights) @ rays.conj().T
            deficit = 1 - float(np.linalg.eigvalsh(posterior)[-1])
            analytic = strength / (2 * concentration + 1)
            require(deficit + 1e-13 >= analytic, "posterior minimum spectral deficit")
            smallest_slack_ratio = min(smallest_slack_ratio, deficit / analytic)
            cases += 1
    return {"cases": cases, "minimum_deficit_over_bound": smallest_slack_ratio}


def run() -> dict:
    return {
        "status": "pass",
        "known_circuit_cases": check_configured_circuit(),
        "qubit_calibration": check_calibration(),
        "posterior": check_posterior_spread(),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
