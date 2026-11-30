---
id: multigrid-dirac-solver-gpu
title: Multigrid Dirac solver for dynamical quark ensembles
short: A solver for the quark propagator equation that converges much faster on large, realistic lattice QCD ensembles.
field: particle
tags:
- lattice-qcd
- multigrid
- linear-solver
- gpu
- dirac-operator
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Propagators on fine lattices with light quarks would take far less machine time, so each ensemble would support many more measurements.
target:
- metric: Time to solution at residual 10⁻¹⁰ on a fixed fine lattice with light Wilson-clover quarks, same hardware as the QUDA multigrid baseline, 8 H100 GPUs
  goal: ≤ 0.5× baseline
- metric: Relative difference of the computed propagator against the QUDA multigrid baseline solution
  goal: ≤ 10⁻⁸
- metric: Setup cost, including adaptive test-vector generation, on the same lattice and hardware
  goal: ≤ 1× baseline setup time
compute: Development needs many solves on a few fine-lattice configurations, plus repeated setup runs. Most work runs on a single multi-GPU node.
starting_points:
- name: QUDA
  url: https://github.com/lattice/quda
  note: GPU library with a mature multigrid solver to use as the baseline.
- name: Grid
  url: https://github.com/paboyle/Grid
  note: Lattice QCD framework with multigrid and Dirac operator implementations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Solving the quark propagator equation is the most expensive step in many lattice QCD calculations. Each solve inverts a huge sparse matrix, the Dirac operator, on a four-dimensional grid. Iterative solvers slow down as the quark mass gets lighter, which is the regime where physical results matter most. Multigrid methods speed this up by solving the problem on a sequence of coarser grids, which fixes the slow, long-wavelength modes.

Multigrid works well for many lattice actions, but it has to be set up for each ensemble. Setup uses test vectors that are relaxed on the fine grid and then combined into the coarse space. Poor test vectors lead to slow convergence, and the setup cost can rival the solve cost on fine lattices with light quarks.

The ask is a solver that beats the best existing multigrid code on time to solution at the same residual, with the same propagator to high precision, and with a setup that costs no more than the baseline.

## Why it matters

Every hadron spectrum, form factor and matrix element calculation on a lattice needs propagators. Faster solves let a group add more source positions and more quark masses to the same ensemble, which lowers statistical errors on every quantity they publish.

## The benchmark

Status: **needed**.

The benchmark uses a fixed set of fine-lattice gauge configurations with light Wilson-clover quarks, generated with a standard action and stored with their seeds. Held-out sources are chosen after the solver is frozen. The harness runs the QUDA multigrid baseline on the same hardware and compares time to solution, setup time and propagator agreement at residual 10⁻¹⁰. Reference hardware is eight H100 GPUs on one node.

## What exists today

The QUDA multigrid solver is the most widely used GPU multigrid for Wilson-type quarks and is highly tuned. Grid also provides multigrid for several actions. Both need careful, lattice-specific setup, and performance varies strongly with quark mass and lattice spacing. Domain-decomposition and deflation methods are used alongside multigrid, but no single method dominates across all cases. Gains of a factor of two over existing tuned code are rare and hard to keep.

## Where to start

Reproduce the QUDA multigrid timings on one fixed configuration first, so the comparison is fair. Then test a different coarse-space construction, such as a larger number of test vectors with a smarter relaxation, and measure both solve and setup time. Try mixed-precision coarse solves and check the residual at each stage. Pick the best setup for each quark mass, and report the crossover points where the new method wins.

## What counts

The solver meets the target when it reaches the stated time at residual 10⁻¹⁰ and matches the baseline propagator within the tolerance. Partial credit goes to a setup that is faster on the same ensemble without a speed gain in the solve, and to a correct solver that is faster on heavier quarks only.
