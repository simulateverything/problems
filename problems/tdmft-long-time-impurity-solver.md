---
id: tdmft-long-time-impurity-solver
title: A long-time solver for driven impurity problems in DMFT
short: A solver that keeps its answers correct for long simulated times, when light drives a strongly interacting electron system.
field: quantum-matter
tags:
- tdmft
- nonequilibrium
- impurity solver
- dmft
- real time
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Simulations of light-driven correlated metals could run for the full time of an experiment, not just the first few femtoseconds.
target:
- metric: Impurity Green's function vs exact diagonalization of a small bath, driven Anderson model, max error over time window
  goal: ≤ 1 % at t = 20 / (hopping scale)
- metric: Error growth rate over time, driven Anderson model with a bath of 10 sites, time to reach 5 % error
  goal: At least 3 times longer than the best published time-dependent solver
- metric: Wall time for 20 time units of evolution, one H100 GPU, bath of 20 sites
  goal: ≤ 6 h
compute: Many time steps on a dense correlation function, usually with a few hundred to a few thousand complex numbers per time step. Long runs need a GPU or a large CPU node, and reference checks need exact diagonalization on small baths.
starting_points:
- name: TRIQS
  url: https://triqs.github.io/
  note: An open C++ and Python toolkit for many-body calculations, with a community around DMFT.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Dynamical mean-field theory, or DMFT, replaces a crystal with a single interacting site coupled to a bath. Solving that impurity problem is the hard step. In real time, when the system is driven by light, the solver must follow how electrons scatter over long periods. Current methods are accurate at short times and then drift, because small errors build up as the simulation runs.

The goal is a solver for the driven impurity problem that stays accurate for times long enough to match experiments. It should carry its own error estimate, so users can see when the answer can no longer be trusted. It should work for the Anderson impurity models that DMFT uses, with a bath that can be discretised in many ways.

The solver is a tool that a DMFT code can call at each step of a driven calculation. Its accuracy must be judged against exact results on small baths, not only against itself.

## Why it matters

People who model light-driven correlated metals and insulators use DMFT to link a lattice model to measured signals such as transient optical response. A solver that holds accuracy over long times lets them check whether an effect survives long enough to be seen.

## The benchmark

Status: **needed**.

Reference data come from exact diagonalization of the same driven Anderson impurity model on small baths, which is exact for the bath size used. The benchmark compares the impurity Green's function over a fixed time window, with drive parameters that are chosen and sealed after the code is frozen. A separate set of bath discretisations is kept back for the final run. The harness reports the error against time, and the time at which error passes 5 %.

## What exists today

Several groups have built real-time impurity solvers, based on perturbation theory, on Keldysh path integrals and on Krylov-space methods. Each is accurate for a while, and then the error grows with time. Their error estimates are often loose. How far they get depends strongly on the interaction strength and the drive, and the best long-time results are for weak to moderate interactions.

## Where to start

- Start from the exact reference: a driven Anderson model with a bath of 6 to 8 sites, solved by exact diagonalization.
- Test a second-order perturbation solver first, to see where it fails.
- Move to a Krylov-space or bath-propagation solver, and measure how the error grows with time.
- Add an error estimate that can be checked against the exact reference, and tune the method so that the estimate is honest.

## What counts

Meeting the long-time error target earns full credit. A solver that passes the short-time target and reports a correct error estimate earns partial credit.
