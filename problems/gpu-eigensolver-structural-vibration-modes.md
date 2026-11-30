---
id: gpu-eigensolver-structural-vibration-modes
title: Eigensolver for vibration modes of huge structures
short: A solver that finds the lowest vibration modes of a very large structural model on one GPU, the modes that decide whether it will resonate.
field: methods
tags:
- eigenvalue
- vibration
- structural
- sparse
- gpu
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Designers and safety engineers could check resonance across whole vehicles, buildings or turbines in one run, at a resolution that is out of reach today.
target:
- metric: Relative error of the lowest 50 eigenvalues (natural frequencies) of a model with 10⁸ degrees of freedom, against a reference eigensolver on the same discretisation
  goal: ≤ 10⁻⁶
- metric: Wall time for the lowest 50 modes of a model with 10⁸ degrees of freedom, one H100 GPU
  goal: ≤ 15 min
- metric: Largest eigenpair residual over the 50 modes, relative to the matrix norm
  goal: ≤ 10⁻⁶
- metric: Licence of the code
  goal: OSI-approved, builds from source
compute: One H100 GPU for benchmark runs, and a 64-core CPU node for the reference. The stiffness and mass matrices for 10⁸ unknowns need tens of gigabytes of memory.
starting_points:
- name: SLEPc
  url: https://slepc.upv.es
  note: An eigensolver library built on PETSc, a reference point for finding the lowest modes of sparse systems.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Every structure has natural frequencies at which it likes to vibrate. A bridge, an aircraft wing or a turbine blade can fail if an external force, such as wind or engine noise, drives one of these frequencies. Engineers find them by solving an eigenvalue problem on a finite element model. The lowest few dozen frequencies and their shapes are what matter.

For a model with hundreds of millions of degrees of freedom, this is expensive. The solver must find many eigenpairs of a huge sparse matrix pair without computing all of them, and the search slows down when several eigenvalues are close together. Iterative methods are the usual choice, but on graphics cards they need careful memory handling and good preconditioning to converge.

The problem asks for a GPU eigensolver that finds the lowest modes of a very large structural model accurately, in minutes on one card, and reports reliable residuals for every mode.

## Why it matters

Structural and mechanical engineers use mode analysis to check designs against resonance and to size dampers. On day one, an analyst would run the modes of a new full-vehicle model, check which frequencies fall in the range of engine or road input, and flag the design for a change.

## The benchmark

Status: **needed**.

The reference is a CPU eigensolver on the same discretised matrices, run to a tight tolerance. The benchmark uses finite element models of elastic structures, built from public geometry, on meshes of up to 10⁸ degrees of freedom. The benchmark keepers generate a held-out set of geometries after the code is frozen, including some with closely spaced eigenvalues. The harness compares eigenvalues with the reference, checks residuals, and records wall time on one H100 GPU.

## What exists today

Sparse eigensolvers such as those in SLEPc and ARPACK, and Krylov-Schur methods, are mature and widely used on CPUs, and some run on GPUs. They work well at moderate sizes. At the largest sizes, memory, run time and convergence when eigenvalues cluster limit what fits on one node. Few open tools report residuals and clustered-eigenvalue cases together.

## Where to start

Start with a shift-invert Lanczos method on a moderate model, and compare with reference eigenvalues. Use a GPU sparse matrix format and check how much time goes to the matrix-vector product, which usually dominates. Add a good preconditioner for the stiffness matrix, such as multigrid, before scaling up. Test on models with clustered eigenvalues, where most methods slow down. Check residuals for every mode, not just the first few.

## What counts

Meeting the eigenvalue, time and residual lines earns full credit. Partial credit goes to a solver that meets the accuracy line on models below 10⁷ degrees of freedom, or one that finds the lowest 10 modes but not 50.
