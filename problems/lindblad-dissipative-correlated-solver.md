---
id: lindblad-dissipative-correlated-solver
title: A solver for dissipative correlated electrons in a bath
short: A solver that follows interacting electrons that lose energy to a surrounding bath, as happens in many real experiments.
field: quantum-matter
tags:
- open quantum system
- lindblad
- dissipation
- correlated electrons
- master equation
difficulty: 47
benchmark: needed
status: open
reviewed: false
unlocks: Models of light-driven materials could include the loss channels that real samples have, and predict how fast a signal decays.
target:
- metric: Steady-state and transient densities vs exact Lindblad evolution, 8-site Hubbard chain with loss, max error
  goal: ≤ 1 %
- metric: Wall time for a 50-unit-time run on 16 lattice sites, one 64-core CPU node
  goal: ≤ 2 h
- metric: Accuracy on a 14-site system where no exact dense reference fits in memory, vs a converged reference method
  goal: ≤ 3 % error on local observables
compute: Evolution of a density matrix or an approximate ensemble of states, with memory that grows quickly with system size. Small-system references run on a workstation, and larger runs need one large CPU node.
starting_points:
- name: QuTiP
  url: https://qutip.org
  note: Open Python tools with Lindblad master equation solvers, the natural reference for small systems.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Real samples are not closed boxes. Electrons exchange energy with phonons, with leads and with other degrees of freedom. The Lindblad master equation is the standard way to model this kind of loss, and it is well understood for a few particles. For many interacting electrons, the density matrix grows too fast to store.

The task is a solver for the Lindblad dynamics of an interacting lattice model, such as a Hubbard chain with loss and gain. The solver should keep the density matrix in a compressed or stochastic form, so that it fits in memory for sizes beyond exact reach. It must also give the steady state and the transient response, which are the quantities experiments measure.

The solver is judged against exact dense evolution on small systems, and against a converged reference method on larger ones.

## Why it matters

Quantum device and materials groups use open-system models to explain how fast a driven signal fades, and to decide whether a loss channel matters. A solver that handles more sites would let them test models that are too large for exact evolution.

## The benchmark

Status: **needed**.

Reference data come from exact dense Lindblad evolution on an 8-site Hubbard chain, and from a converged reference method on a 14-site system. The benchmark uses loss rates and interaction strengths sealed after the code is frozen. A separate set of loss channels is held back for the final run. The harness reports the error in local densities and in the steady state, and the wall time on one reference node.

## What exists today

Exact Lindblad evolution is accurate but limited to a handful of sites. Stochastic unravelling and some tensor-network approaches reach larger systems, but their error is harder to control at long times. Mean-field approximations for dissipative Hubbard models are cheap and often qualitatively right, but their error is not well bounded.

## Where to start

- Use an 8-site Hubbard chain with a single loss channel and exact dense evolution as the reference.
- Try a stochastic unravelling, and measure how many trajectories are needed for a given error.
- Add a second loss channel and a steady-state solver, and check the steady state against the exact result.
- Scale to 14 or 16 sites and compare with a converged reference.

## What counts

Meeting the 14-site accuracy target and the run time target earns full credit. Correct results on the 8-site reference with a clear error bound earn partial credit.
