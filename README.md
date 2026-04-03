# qiskit-multiple-systems

Multi-qubit quantum systems using Qiskit — exploring composite Hilbert spaces, tensor products, partial measurements, and entanglement in larger systems.

## What This Shows

When you combine multiple qubits, the state space grows exponentially:
- 1 qubit → 2D space
- 2 qubits → 4D space  
- 3 qubits → 8D space
- n qubits → 2ⁿ-dimensional space

This project explores how to work with these composite quantum systems.

## Key Concepts

### Tensor Products
The joint state of two independent qubits is their tensor product:

```
|ψ₁⟩ ⊗ |ψ₂⟩ = combined 4D state vector
```

### Separable vs Entangled States
- **Separable**: Can be written as a tensor product of individual qubit states
- **Entangled**: Cannot be factored — the qubits have quantum correlations

### Partial Measurement
Measuring one qubit in a multi-qubit system **collapses** the state of all entangled qubits.

## Files

- `multiple_systems.py` — Composite state construction, partial measurements, entanglement detection, and reduced density matrices

## Requirements

```bash
pip install qiskit numpy
```

## Run

```bash
python multiple_systems.py
```

## Topics Covered

- Building multi-qubit state vectors from scratch
- Tensor products of states and operators
- Separable vs entangled state detection
- Partial measurement and post-measurement states
- Reduced density matrices (tracing out subsystems)
- Schmidt decomposition for entanglement quantification

## Part of

A series of Qiskit learning projects exploring quantum computing fundamentals.
