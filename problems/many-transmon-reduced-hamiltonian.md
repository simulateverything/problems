---
id: many-transmon-reduced-hamiltonian
title: Reduced models for hundred-qubit transmon Hamiltonians
short: A method that shrinks the physics of a large transmon chip into a small model, with a stated bound on the error it introduces.
field: quantum-tech
tags:
- superconducting
- hamiltonian
- model reduction
- transmon
- many-body
- tensor network
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Designers and simulation teams could model whole processors with hundreds of qubits, not just small clusters, while keeping the errors known.
target:
- metric: Energy level error vs full diagonalization on chains of up to 12 transmons, maximum absolute error
  goal: ≤ 1 MHz
- metric: Gate error prediction vs full simulation on up to 12 coupled transmons, absolute error
  goal: ≤ 10⁻⁴
- metric: Wall time for a 200-transmon chip model, one 64-core CPU node
  goal: ≤ 10 min
compute: Small validation runs fit on a workstation. The large case needs a server with many cores and a few hundred gigabytes of memory.
starting_points:
- name: QuTiP
  url: https://github.com/qutip/qutip
  note: Open Python toolkit for quantum systems that contains exact diagonalization and reference simulations for small systems.
- name: scqubits
  url: https://github.com/scqubits/scqubits
  note: Open package with multi-transmon Hamiltonians that can serve as the exact reference for small cases.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A processor is a network of coupled transmon qubits. The full quantum state of a network grows exponentially with the number of qubits, so exact simulation stops at about a dozen. Many open questions, such as crosstalk, leakage to higher levels and frequency crowding, depend on the whole chip. Simulating those effects needs a model that is far smaller than the full Hilbert space but still correct.

Some approaches truncate the number of levels per qubit or keep only nearby couplings. These often work well for small clusters but give no clear error bound when the chip grows.

The open problem is a reduction method that takes a chip Hamiltonian and returns a smaller model. It should come with an estimate of its error, and the estimate should hold for chips much larger than those that can be checked exactly.

## Why it matters

Teams that design processors need to predict how errors spread across a chip. A reduced model with a known error lets them run long-range studies that exact simulation cannot reach, such as scans over frequency plans and crosstalk patterns.

## The benchmark

Status: **needed**.

The reference is exact diagonalization or converged time evolution on chains and small lattices of up to 12 transmons, with parameters drawn from a fixed distribution. Larger chips are tested on a separate set of lattices and frequency plans fixed before the method is run. The harness reports the maximum energy error on the small cases, the gate error against full simulation, and the wall time on a 64-core CPU node. The held-out part is a hidden set kept back by the benchmark keepers, and it is generated after the code is frozen.

## What exists today

Exact simulation handles about a dozen transmons on a workstation, and open tools support that size well. Truncation to a few levels and nearest-neighbour coupling is common and works for simple chains. Tensor-network and effective-Hamiltonian methods exist for related spin and boson systems, but they have not been widely tested on transmon lattices with realistic frequency plans. A tested reduction with an explicit error bound for chips of 100 or more qubits is not established.

## Where to start

Start with the exact spectrum of chains of 4 to 8 transmons and check the reduced energies against it. Use a Schrieffer-Wolff transformation to remove the couplings that are far off resonance, and measure how the error changes as the cut-off moves. Then add a tensor-network representation for the states that matter, and test a gate on a 12-qubit chain against full simulation.

## What counts

Meets the target when the energy and gate error lines are met on the small cases and the time line is met on the 200-transmon chip. Partial credit is given for a method that meets the energy line but has no error bound, or that meets the time line but only on chains with nearest-neighbour coupling.
