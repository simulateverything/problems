---
id: exact-cluster-time-propagator
title: A GPU propagator for exact real-time dynamics of 28-site clusters
short: A fast GPU code that evolves an exact quantum state of about 28 interacting electrons, so that real-time runs can be checked exactly.
field: quantum-matter
tags:
- exact diagonalization
- real-time dynamics
- gpu
- fermion cluster
- quench
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Every approximate real-time method could be tested against exact runs of a realistic cluster, not only very small ones.
target:
- metric: Time-evolved state overlap vs a reference exact code, 28-site Hubbard cluster, after a quench, absolute error
  goal: ≤ 10⁻⁶
- metric: Wall time for 20 units of time on 28 sites, one H100 GPU
  goal: ≤ 2 h
- metric: Peak GPU memory for 28 sites at half filling, one H100 GPU
  goal: ≤ 80 GB
compute: Exact evolution of a state in a Hilbert space of very large dimension, with one sparse matrix-vector product per time step. One GPU with large memory is needed for the largest size.
starting_points:
- name: QuTiP
  url: https://qutip.org
  note: Python tools for time evolution of small quantum systems, useful for checks on tiny sizes.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Exact calculations are the gold standard for testing methods in quantum many-body physics, but they are limited to small systems. A cluster of 28 interacting electrons on a lattice has a state space so large that the state itself is a challenge to store. Still, a carefully written code can evolve it in time on one large GPU.

The task is an exact real-time propagator for lattice fermion clusters up to about 28 sites, with symmetry used to reduce memory. It should handle quenches and pulses, and produce the time-evolved state and simple observables at fixed intervals.

Because the code is exact up to rounding, its value is as a judge: other methods can be scored against it. Speed and memory are the main challenges.

## Why it matters

Method developers who build approximate real-time solvers need exact references that are larger than a few sites. A fast exact propagator gives them a trusted judge for quench and pulse tests, and gives students a way to see real-time dynamics without approximation.

## The benchmark

Status: **needed**.

Reference data come from a trusted exact code run on the same clusters, at small sizes where both fit. The benchmark uses quench parameters fixed after the code is frozen, and a set of 28-site runs kept back for the final check, with the reference run on a large cluster node. The harness reports the state error at fixed times, the wall time, and the peak memory on one reference GPU.

## What exists today

Exact diagonalization codes exist for static properties of clusters of about this size, and time propagation is available in some general-purpose libraries. Real-time exact runs at 28 sites are possible but slow, and most are done on CPUs with large memory. A GPU code with full symmetry reduction is not a standard tool.

## Where to start

- Build the Hilbert space for a 16-site cluster with particle number and spin symmetry, and check the state dimension.
- Write a sparse propagator on the GPU, and check against a reference code at 16 sites.
- Extend to 28 sites, using symmetry to fit in memory, and record the peak memory.
- Test on a quench and a pulse, and compare with the reference on each.

## What counts

Meeting the overlap target at 28 sites on one GPU earns full credit. An exact propagator that matches the reference up to 24 sites earns partial credit.
