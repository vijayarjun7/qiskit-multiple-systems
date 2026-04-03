"""
multiple_systems.py
===================
Explores multi-qubit quantum systems using Qiskit.

Covers:
  - Building composite state vectors (tensor products)
  - Separable vs entangled states
  - Partial measurements and post-measurement states
  - Reduced density matrices (partial trace)

Requirements:
  pip install qiskit numpy
"""

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, DensityMatrix, partial_trace, state_fidelity

# ── 1. Building Multi-Qubit States ────────────────────────────────────────
print("=" * 60)
print("1. Multi-Qubit State Construction")
print("=" * 60)

# Single qubit states
zero = Statevector([1, 0])   # |0⟩
one  = Statevector([0, 1])   # |1⟩
plus = Statevector([1/np.sqrt(2), 1/np.sqrt(2)])  # |+⟩

# Tensor products to build 2-qubit states
state_00 = zero.expand(zero)   # |00⟩
state_01 = one.expand(zero)    # |01⟩ (Qiskit: rightmost = qubit 0)
state_pp = plus.expand(plus)   # |++⟩

print(f"  |00⟩ = {state_00.data.round(3)}")
print(f"  |++⟩ = {state_pp.data.round(3)}")
print(f"  Probabilities for |++⟩: {state_pp.probabilities_dict()}")

# ── 2. Separable vs Entangled States ──────────────────────────────────────
print("\n" + "=" * 60)
print("2. Separable vs Entangled States")
print("=" * 60)

# Separable: |+⟩|+⟩ — can be written as product of two states
separable = state_pp
dm_sep = DensityMatrix(separable)

# Entangled: Bell state |Φ+⟩ = (|00⟩ + |11⟩)/√2
qc_bell = QuantumCircuit(2)
qc_bell.h(0)
qc_bell.cx(0, 1)
bell = Statevector(qc_bell)
dm_bell = DensityMatrix(bell)

print(f"  Separable |++⟩:   {separable.data.round(3)}")
print(f"  Entangled |Φ+⟩:   {bell.data.round(3)}")

# Purity: Tr(ρ²) = 1 for pure states, < 1 for mixed (entangled subsystems)
rho_sep_q0  = partial_trace(dm_sep,  [1])  # trace out qubit 1
rho_bell_q0 = partial_trace(dm_bell, [1])  # trace out qubit 1

purity_sep  = np.trace(rho_sep_q0.data  @ rho_sep_q0.data).real
purity_bell = np.trace(rho_bell_q0.data @ rho_bell_q0.data).real

print(f"\n  Reduced state purity (qubit 0 alone):")
print(f"    Separable |++⟩:  purity = {purity_sep:.4f}  (= 1.0 → separable)")
print(f"    Entangled |Φ+⟩:  purity = {purity_bell:.4f}  (< 1.0 → entangled!)")

# ── 3. Partial Measurement ─────────────────────────────────────────────────
print("\n" + "=" * 60)
print("3. Partial Measurement Effects")
print("=" * 60)

print(f"  Bell state |Φ+⟩ probabilities: {bell.probabilities_dict()}")
print(f"  Only |00⟩ and |11⟩ are possible — measuring qubit 0")
print(f"  instantly determines qubit 1.")

# Measure qubit 0 of Bell state
outcome_0, post_state_0 = bell.measure([0])  # measure qubit 0
print(f"\n  If qubit 0 measured as: {outcome_0}")
print(f"  Post-measurement state: {post_state_0.data.round(3)}")

# ── 4. Three-Qubit System ──────────────────────────────────────────────────
print("\n" + "=" * 60)
print("4. Three-Qubit GHZ System")
print("=" * 60)

qc_ghz = QuantumCircuit(3)
qc_ghz.h(0)
qc_ghz.cx(0, 1)
qc_ghz.cx(1, 2)
ghz = Statevector(qc_ghz)

print(f"  GHZ state dimension: {len(ghz.data)}D  (2³ = 8)")
print(f"  Non-zero amplitudes:")
for i, amp in enumerate(ghz.data):
    if abs(amp) > 1e-10:
        print(f"    |{i:03b}⟩  amp = {amp:.4f}  prob = {abs(amp)**2:.4f}")

print(f"\n  All three qubits entangled:")
for q in range(3):
    others = [i for i in range(3) if i != q]
    rho_q = partial_trace(DensityMatrix(ghz), others)
    purity = np.trace(rho_q.data @ rho_q.data).real
    print(f"    Qubit {q} alone: purity = {purity:.4f}  (maximally mixed → entangled)")

print("\nDone! Multi-qubit systems scale exponentially but Qiskit handles it all.")
