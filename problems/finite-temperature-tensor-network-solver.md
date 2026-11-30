---
id: finite-temperature-tensor-network-solver
title: A finite-temperature tensor network solver for lattice electrons
short: A tensor network method that gives thermal properties of lattice electrons, not only the ground state, for systems too large for exact diagonalization.
field: quantum-matter
tags:
- finite-temperature
- tensor-network
- thermal-state
- purification
- lattice-electrons
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Experimentalists could compare thermodynamic data, such as specific heat and entropy, with a method that works down to low temperature on large clusters.
target:
- metric: Internal energy at temperature T on a 4×4 Hubbard cluster, against exact diagonalization, relative error
  goal: ≤ 1%
- metric: Entropy per site at the lowest reachable temperature on a 6×6 Hubbard cluster, against quantum Monte Carlo with a sign-free model, error
  goal: ≤ 0.02 k_B
- metric: Wall time for one thermal state on an 8×8 cluster at 10× the bandwidth in inverse temperature, one 32-core CPU node
  goal: ≤ 24 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few CPU-days per temperature scan on one node. Low temperatures need larger bond dimensions.
starting_points:
- name: ITensor
  url: https://itensor.org
  note: An open tensor network library that can handle purification-style thermal states.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most tensor network work targets the ground state, the lowest-energy state. Thermodynamic data needs the state at finite temperature, which is a mixed state of many electron configurations. Purification methods handle this by adding auxiliary copies of the system, so the mixed state becomes a pure state that a tensor network can store.

The auxiliary copies double the size of the problem, and the entanglement at finite temperature can be large. Errors build up as temperature is lowered, and it is often unclear whether a result has converged.

The task is to build a finite-temperature tensor network solver for a lattice electron model, with purification or a similar scheme. It must reproduce exact results on small clusters and give thermodynamic quantities on larger clusters within the accuracy targets.

## Why it matters

Experimental and theoretical groups studying thermodynamics of correlated materials would use it on day one to compare measured specific heat or entropy with a model, at temperatures where simpler methods fail.

## The benchmark

Status: **needed**.

Exact diagonalization on a 4×4 cluster gives exact thermal energies. The entropy reference on the 6×6 cluster is from a sign-free quantum Monte Carlo model, which is only valid at parameters where the sign problem is absent. The benchmark keepers choose held-out temperatures and clusters after the code is frozen. Reference hardware is one 32-core CPU node. The harness reports the energy error, the entropy error and the run time.

## What exists today

Finite-temperature tensor networks exist in several research codes for one-dimensional systems and small two-dimensional clusters. Going to larger two-dimensional clusters at low temperature is costly, and convergence is hard to check. Few open tools provide this with documented accuracy.

## Where to start

Compute the thermal energy of a 2×2 cluster and check it against exact diagonalization across temperatures. Extend to 4×4 and add the purification step. Track the entropy as temperature is lowered, and check it against the sign-free quantum Monte Carlo reference. Document the bond dimension at which each result converges.

## What counts

Meets the target if the energy, entropy and time lines hold on held-out cases. Partial credit goes to exact agreement on the 4×4 cluster and to a convergent entropy result on a 6×6 cluster at one temperature.
