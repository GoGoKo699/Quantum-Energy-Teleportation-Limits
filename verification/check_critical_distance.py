#!/usr/bin/env python3
"""Check the one-site critical Ising energy response on finite rings."""

from __future__ import annotations

import json

import numpy as np

from check_critical_ising import close, ising_hamiltonian, require


I = np.eye(2, dtype=np.complex128)
X = np.array([[0, 1], [1, 0]], dtype=np.complex128)
Y = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
Z = np.diag([1, -1]).astype(np.complex128)
PAULIS = (X, Y, Z)
RING_SIZES = (6, 8, 10)
SAMPLE_COUNT = 384


def on_bob(operator: np.ndarray) -> np.ndarray:
    return np.kron(np.kron(I, operator), I)


def local_hamiltonian() -> np.ndarray:
    left_bond = np.kron(np.kron(X, X), I)
    right_bond = np.kron(np.kron(I, X), X)
    return -on_bob(Z) - left_bond - right_bond


def ground_vector(size: int) -> np.ndarray:
    even = np.array([index.bit_count() % 2 == 0 for index in range(1 << size)])
    hamiltonian = ising_hamiltonian(size)
    _, vectors = np.linalg.eigh(hamiltonian[np.ix_(even, even)])
    ground = np.zeros(1 << size)
    ground[even] = vectors[:, 0]
    return ground


def marginal(ground: np.ndarray, size: int, separation: int) -> np.ndarray:
    sites = (0, separation - 1, separation, separation + 1)
    axes = [size - 1 - site for site in sites]
    axes.extend(axis for axis in range(size) if axis not in axes)
    matrix = ground.reshape([2] * size).transpose(axes).reshape(16, -1)
    return (matrix @ matrix.conj().T).reshape(2, 8, 2, 8)


def conditional_matrices(state: np.ndarray) -> np.ndarray:
    return np.array([
        np.einsum("ab,btau->tu", operator, state)
        for operator in (I, *PAULIS)
    ])


def expectation(state: np.ndarray, operator: np.ndarray) -> float:
    return float(np.trace(state @ operator).real)


def d_term(left: np.ndarray, right: np.ndarray, energy: np.ndarray) -> np.ndarray:
    product = left.conj().T @ right
    return left.conj().T @ energy @ right - (product @ energy + energy @ product) / 2


def sphere_points() -> np.ndarray:
    rng = np.random.default_rng(20261202)
    points = rng.normal(size=(SAMPLE_COUNT, 3))
    points /= np.linalg.norm(points, axis=1, keepdims=True)
    return np.concatenate((points, np.eye(3), -np.eye(3)))


def check_separation(ground: np.ndarray, size: int, separation: int) -> dict:
    reference, *responses = conditional_matrices(marginal(ground, size, separation))
    responses = np.array(responses)
    energy = local_hamiltonian()
    bob_paulis = tuple(on_bob(operator) for operator in PAULIS)
    generators = np.array([1j * (energy @ op - op @ energy) for op in bob_paulis])
    cost_basis = (np.eye(8), *(1j * op for op in bob_paulis))
    quaternion_form = np.array([
        [left.conj().T @ energy @ right for right in cost_basis]
        for left in cost_basis
    ])
    dissipative_form = np.array([
        [d_term(left, right, energy) for right in bob_paulis]
        for left in bob_paulis
    ])

    yy = expectation(responses[1], bob_paulis[1])
    magnetization = expectation(reference, bob_paulis[2])
    close(np.einsum("iab,ba->i", generators, reference), 0, "Ground-state force")
    force = np.einsum("iab,jba->ji", generators, responses)
    expected_force = 2 * yy * np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]])
    force_error = close(force, expected_force, "Pauli response")
    reference_form = np.einsum("ijab,ba->ij", dissipative_form, reference)
    close(reference_form.real, magnetization * np.diag([2, 6, 4]), "Local real form")

    def optimize(effect: np.ndarray) -> tuple[float, np.ndarray, np.ndarray]:
        branch = reference + np.einsum("i,ijk->jk", effect, responses)
        # Every qubit unitary up to phase is a real unit quaternion.
        matrix = np.einsum("ijab,ba->ij", quaternion_form, branch).real
        close(matrix, matrix.T, "Real quaternion cost symmetry")
        eigenvalues, eigenvectors = np.linalg.eigh(matrix)
        rotation = np.einsum("i,iab->ab", eigenvectors[:, 0], cost_basis)
        post_rotation = rotation @ branch @ rotation.conj().T / np.trace(branch).real
        gain = expectation(branch, energy) - float(eigenvalues[0])
        return gain, post_rotation, rotation

    pole = np.array([0.0, 1.0, 0.0])
    value, state, rotation = optimize(pole)
    close(optimize(-pole)[0], value, "Equal Y-pole yields")
    cost = 2 * magnetization
    signal = 2 * yy
    expected = signal**2 / (2 * (np.hypot(cost, signal) + cost))
    formula_error = close(value, expected, "Y-measurement value")

    # At the optimal unitary, the envelope derivative is the same energy
    # difference evaluated on the unnormalized branch derivative. The
    # path (0, sqrt(1-z^2), z) has tangent (0, 0, 1) at the pole.
    pole_tangent = expectation(responses[2], energy - rotation.conj().T @ energy @ rotation)

    highest_excess = 0.0
    smallest_slack = np.inf
    largest_stationarity_error = 0.0
    for effect in sphere_points():
        gain, rotated, _ = optimize(effect)
        force_error_after = close(
            np.einsum("iab,ba->i", generators, rotated), 0, "Optimized branch force"
        )
        largest_stationarity_error = max(largest_stationarity_error, force_error_after)
        slack = np.einsum("ijab,ba->ij", dissipative_form, rotated)
        close(slack, slack.conj().T, "Complex Kraus cost Hermiticity")
        smallest_slack = min(smallest_slack, float(np.linalg.eigvalsh(slack)[0]))
        highest_excess = max(highest_excess, gain - value - pole_tangent * effect[2])

    require(smallest_slack > 0, "A sampled optimized branch was not strictly CP-passive")
    close(highest_excess, 0.0, "Sampled measurement affine-support excess")

    # Check the reference identity on an explicit nonunitary local channel
    # in one optimized branch. The complex cost form certifies all local
    # channels at each checked stationary branch, including this example.
    strength = 0.2
    kraus = (
        np.diag([1.0, np.sqrt(1 - strength)]),
        np.array([[0.0, np.sqrt(strength)], [0.0, 0.0]]),
    )
    direct = 0.0
    quadratic = 0.0
    for operator in kraus:
        embedded = on_bob(operator)
        centered = on_bob(operator - np.trace(operator) * I / 2)
        direct += expectation(state, embedded.conj().T @ energy @ embedded)
        quadratic += expectation(state, d_term(centered, centered, energy))
    direct -= expectation(state, energy)
    channel_error = close(direct, quadratic, "Energy cost of explicit damping")
    require(direct > 0, "The explicit damping channel lowered the optimized branch energy")

    return {
        "N": size,
        "separation": separation,
        "Y_measurement_yield_over_J": value,
        "YY": yy,
        "maximum_affine_support_excess_over_J": highest_excess,
        "minimum_complex_Kraus_slack_over_J": smallest_slack,
        "maximum_absolute_errors": {
            "channel_identity": channel_error,
            "optimized_stationarity": largest_stationarity_error,
            "pauli_force": force_error,
            "yield_formula": formula_error,
        },
    }


def main() -> None:
    rows = []
    for size in RING_SIZES:
        ground = ground_vector(size)
        for separation in range(2, size // 2 + 1):
            rows.append(check_separation(ground, size, separation))
    print(json.dumps({
        "check": "critical_ising_one_site_distance",
        "ok": True,
        "sphere_samples_per_ring_and_separation": SAMPLE_COUNT + 6,
        "rings_and_separations": rows,
        "scope": (
            "Finite-ring checks of the response, quaternion optimum, all-channel "
            "certificate at sampled effects, and sampled measurement support. The "
            "infinite-chain optimum follows from the proof in science/critical_distance.md."
        ),
    }, indent=2, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
