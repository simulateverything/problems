---
id: neural-excited-states-clusters
title: A neural excited-state solver for small lattice electron clusters
short: A neural network method that finds the first few excited states of interacting electrons on a lattice, not only the ground state.
field: quantum-matter
tags:
- neural quantum states
- excited states
- lattice electrons
- variational method
- cluster
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Excited states, which set optical and transport responses, could be obtained for lattice models too large for exact methods.
target:
- metric: First four excited-state energies vs exact diagonalization on a 16-site Hubbard cluster, max relative error
  goal: ≤ 0.5 %
- metric: Orthogonality between computed states, same cluster, max overlap
  goal: ≤ 10⁻³
- metric: Wall time for four excited states on a 24-site cluster, one H100 GPU
  goal: ≤ 6 h
compute: Optimisation of several networks at once, with orthogonality enforced, over sampled configurations. One GPU is enough for clusters of this size.
starting_points:
- name: NetKet
  url: https://www.netket.org
  note: Open library for neural quantum states and variational Monte Carlo, with tools for excited states.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The ground state of a lattice model tells us about equilibrium. Excited states tell us how the system responds to light and to probes. Finding them is harder, because each excited state must be orthogonal to the ones below it, and errors in one state can leak into the next.

Exact diagonalization gives excited states for small clusters, and tensor networks can reach some of them in one dimension. Neural quantum states could extend this to larger two-dimensional clusters, but controlling the orthogonality and the energy error of each state is a real challenge.

The task is a neural method for the lowest four to six excited states of a Hubbard cluster, with the orthogonality and energy error checked at each step. It must agree with exact diagonalization on small clusters and be reliable on the larger ones.

## Why it matters

Those who compute optical and spectroscopic responses for lattice electrons need excited states as input. A reliable neural method would allow response calculations on clusters too large for exact diagonalization.

## The benchmark

Status: **needed**.

Reference data come from exact diagonalization of a 16-site Hubbard cluster, where the low excited states are known exactly. The benchmark uses parameter values fixed after the method is frozen, and a 24-site cluster with a converged reference held back for the final check. The harness reports the excited-state energy error, the orthogonality, and the wall time for four states on one reference GPU.

## What exists today

Variational methods for excited states exist for several lattice models, and they work well for the lowest states of small systems. Accuracy for higher states, and for two-dimensional clusters of moderate size, is harder to establish. Few neural methods have been tested against exact excited states at this scale.

## Where to start

- Find the ground state of a 10-site cluster with a neural method, and check it against exact diagonalization.
- Add the first excited state with an orthogonality penalty, and test its energy.
- Add the next states, and track the error of each.
- Scale to 16 sites, and compare with the exact excited states.

## What counts

Meeting the energy and orthogonality targets on the 16-site cluster earns full credit. A method that gets the first excited state right on a 10-site cluster earns partial credit.
