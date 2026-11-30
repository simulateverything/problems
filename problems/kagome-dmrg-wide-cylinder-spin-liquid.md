---
id: kagome-dmrg-wide-cylinder-spin-liquid
title: A DMRG workflow for kagome spin liquids on wide cylinders
short: A density matrix renormalization group workflow that finds the ground state of kagome spin models on wide cylinders, to test spin liquid candidates.
field: quantum-matter
tags:
- dmrg
- kagome-lattice
- cylinders
- spin-liquid
- tensor-network
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Theorists could check whether a spin liquid gap survives on wider lattices, a question that small clusters cannot settle.
target:
- metric: Ground-state energy per site on a 4-leg kagome cylinder, against exact diagonalization on the same cylinder, relative error
  goal: ≤ 10⁻⁴
- metric: Spin gap in the converged ground state on a 6-leg cylinder, against a converged reference at higher bond dimension, absolute error
  goal: ≤ 0.005 J
- metric: Wall time for one 6-leg cylinder at bond dimension 4000, one 32-core CPU node with 256 GB memory
  goal: ≤ 72 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Several CPU-days per parameter point on a large memory node. Bond dimension drives the cost.
starting_points:
- name: TeNPy
  url: https://github.com/tenpy/tenpy
  note: An open library with DMRG tools for finite cylinders of lattice spin models.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Kagome spin liquid candidates are hard to pin down, because their gaps and orders show up only at sizes that exact methods cannot reach. Cylinders with a few legs are a middle ground, and DMRG can treat them accurately. Whether the spin gap survives as the cylinder widens is a key test.

The correct way to extrapolate from narrow to wide cylinders is not obvious, and boundary effects can mimic a gap. Bond dimensions needed for a converged gap are large on wide cylinders.

The task is to build a DMRG workflow for the kagome Heisenberg model on cylinders with 4 and 6 legs. It should check the energies against exact diagonalization on the narrow cylinder, converge the spin gap on the wide one, and report the boundary-condition dependence.

## Why it matters

Theorists proposing kagome spin liquid states would use it on day one to test whether a predicted gap survives on wider lattices, which decides whether the candidate is still viable.

## The benchmark

Status: **needed**.

Exact diagonalization on the 4-leg cylinder gives the exact energy. The 6-leg spin gap is compared with a converged reference from the same code at higher bond dimension and with an independent code, on held-out couplings chosen by the benchmark keepers after the workflow is frozen. Reference hardware is one 32-core CPU node with 256 GB memory. The harness reports the energy error, the gap error and the run time.

## What exists today

DMRG studies of kagome cylinders are in the research literature and show that these models are hard to converge at the widths needed. Gaps on wide cylinders depend on boundary conditions and bond dimension. Open workflows with documented convergence on held-out couplings are not standard.

## Where to start

Set up the kagome Heisenberg model on a 4-leg cylinder and check the energy against exact diagonalization. Add the spin-sector conservation and track the ground-state energy against bond dimension. Compute the 6-leg spin gap with two boundary conditions and check the difference. Then run the held-out couplings and compare with the reference.

## What counts

Meets the target if the energy, gap and time lines hold on held-out couplings. Partial credit goes to exact agreement on the 4-leg cylinder and to a 6-leg gap converged within the gap target at one coupling.
