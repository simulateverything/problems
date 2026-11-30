---
id: gpu-casscf-orbital-optimization-single-node
title: GPU orbital optimization for CASSCF on one node
short: A graphics-card version of the orbital optimization in multireference calculations, which is the step that limits the size of problems chemists can solve.
field: chemistry
tags:
- gpu
- casscf
- multireference
- orbital optimization
- active space
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Multireference calculations on transition-metal complexes could use larger active spaces on a single GPU node, instead of being cut down to fit the CPU budget.
target:
- metric: Maximum deviation in converged CASSCF energy versus a trusted CPU reference code, same active space and basis, held-out complexes
  goal: ≤ 10⁻⁶ hartree
- metric: Wall time for a CASSCF optimization with 16 active orbitals and 16 active electrons on a 40-atom complex, one H100 GPU
  goal: ≤ 24 h
- metric: Speedup of the orbital optimization step over the same step on one 32-core CPU node with the reference code
  goal: ≥ 8 times faster
compute: Several CPU-months to build and test the GPU kernels. Each validation complex takes a day on one GPU and several days on the CPU reference.
starting_points:
- name: OpenMolcas
  url: https://gitlab.com/Molcas/OpenMolcas
  note: Open multireference code with CASSCF whose results are the reference for the port.
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with CASSCF routines that can be used for smaller cross-checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Complete active space self-consistent field, or CASSCF, is the basic multireference method for molecules where several electron arrangements matter. Its cost is set by the orbital optimization, which repeatedly transforms and contracts large integral arrays. For transition-metal complexes with many active orbitals, this step limits what can be done on a CPU node within a reasonable time.

The problem is to port the orbital optimization to a graphics card so that CASSCF runs faster on the same molecules, with energies matching a trusted CPU code to a tight tolerance. The port must handle the large active-space integral transformations within the memory of one card, and it must converge to the same state as the CPU run.

Faster CASSCF would let inorganic and organometallic chemists use larger active spaces than they can afford now.

## Why it matters

Inorganic chemists who study spin states of metal complexes need active spaces large enough to capture the metal and its ligands. On day one, a team could run a CASSCF with a larger active space on a complex they would otherwise have trimmed.

## The benchmark

Status: **needed**.

Reference energies come from the CPU CASSCF in a trusted code on the same active spaces and basis, generated before the port is frozen. A held-out set of transition-metal complexes is chosen once by the benchmark keepers. The harness compares converged energies and the state reached, and times a 16-orbital CASSCF on one H100 and the orbital optimization on one 32-core CPU node.

## What exists today

CASSCF is available in several CPU codes, with orbital optimization in the most used ones. GPU implementations of the two-electron integral transformations exist for some methods, but the full orbital optimization on GPU is less common. Calculations with large active spaces take days on CPU nodes.

## Where to start

Start with a small active space on a diatomic molecule and match the CPU energy. Port the integral transformation first, since it dominates the cost, and check the energy after each change. Then port the orbital rotation and convergence steps, and check that the same state is reached. Test on a complex with a moderate active space before the held-out run.

## What counts

A submission meets the target if held-out CASSCF energies agree to 10⁻⁶ hartree and a 16-orbital calculation on a 40-atom complex runs within 24 hours on one H100. Partial credit goes to a validated GPU integral transformation and to a correct orbital optimization on small active spaces.
