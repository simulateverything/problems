---
id: thermoelectric-correlated-bands-solver
title: A thermoelectric response solver for correlated band models
short: A solver that predicts how much a correlated metal's heat drives an electric voltage, the Seebeck and Nernst response.
field: quantum-matter
tags:
- seebeck
- nernst
- thermoelectric
- correlated bands
- transport
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Thermoelectric and transport studies of correlated materials could be checked with one consistent set of numbers, not several rough ones.
target:
- metric: Seebeck coefficient vs exact small-cluster Kubo response, Hubbard model with 12 sites, absolute error
  goal: ≤ 5 % of the peak value
- metric: Seebeck coefficient vs a converged reference on a 2D lattice, same model, relative error over temperature
  goal: ≤ 10 %
- metric: Wall time for a full temperature scan, one 64-core CPU node, 2D lattice of 128 × 128 k-points
  goal: ≤ 4 h
compute: Frequency and momentum sums for thermal and electrical response, with a self-energy from a many-body approximation. A CPU node is enough for lattice runs of moderate size.
starting_points:
- name: TRIQS
  url: https://triqs.github.io/
  note: Open toolkit with Green's function and response tools that a solver could be built on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A temperature difference across a material can drive an electric voltage. The ratio of the two is the Seebeck coefficient, and its sign and size reveal details of the electron structure. In correlated metals, the coefficient can depend strongly on temperature and on how far the electrons are from a simple band picture.

Computing it needs thermal and electrical response functions, which are linked through the same electrons. Simple band estimates often miss the correlation effects, and full many-body calculations are costly and rarely checked on common models.

The task is a solver for the Seebeck and Nernst response of a correlated lattice model, computed consistently from the same self-energy. It should agree with exact small-cluster results, and should give a converged answer for larger lattices.

## Why it matters

Thermoelectric researchers and quantum materials groups use these coefficients to rank materials and to test models. A consistent solver means a model that fits the Seebeck data can be checked against the resistivity from the same calculation.

## The benchmark

Status: **needed**.

Reference data come from exact Kubo responses on a 12-site Hubbard cluster, and from a converged reference on a 2D lattice. The benchmark uses model parameters fixed after the code is frozen, and a second lattice size held back for the final check. The harness reports the Seebeck error at the cluster and lattice level, and the wall time for a temperature scan on one reference node.

## What exists today

Band-based Seebeck calculations are standard and fast, but they ignore many correlation effects. Many-body estimates exist for some models, usually with approximate self-energies. A consistent treatment that is tested on exact clusters and on lattices is rare.

## Where to start

- Reproduce the exact cluster Seebeck coefficient for a small Hubbard cluster.
- Compare a band-based estimate with the cluster result, and see where it fails.
- Add a self-energy from a standard approximation, and check it against the cluster.
- Extend to a 2D lattice, and compare with a converged reference.

## What counts

Meeting the cluster and lattice targets earns full credit. A solver that matches the cluster result, with error bars, earns partial credit.
