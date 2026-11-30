---
id: optical-drude-weight-solver
title: An optical conductivity solver for correlated metals
short: A solver that predicts how a correlated metal absorbs light across frequencies, from its Drude peak to its mid-infrared tail.
field: quantum-matter
tags:
- optical conductivity
- drude weight
- correlated metal
- infrared
- kubo formula
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Infrared measurements of correlated metals could be fitted with one consistent model, so the mass enhancement and the scattering are both pinned down.
target:
- metric: Optical conductivity vs exact diagonalization of a 12-site Hubbard cluster, relative error over frequency
  goal: ≤ 3 %
- metric: Drude weight vs a converged reference on a 2D lattice, relative error at three interaction strengths
  goal: ≤ 5 %
- metric: Wall time for a frequency scan of 500 points on a 2D lattice of 128 × 128 k-points, one 64-core CPU node
  goal: ≤ 3 h
compute: Frequency-resolved correlation functions summed over a momentum grid, with a many-body self-energy. A CPU node is enough for moderate lattices.
starting_points:
- name: TRIQS
  url: https://triqs.github.io/
  note: Open many-body toolkit with tools for Green's functions and response functions.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When light hits a metal, part of it is reflected and part is absorbed. The absorption, plotted against frequency, shows a sharp peak at low energy from free electrons, and a broader band from the electrons interacting with each other. In correlated metals, these two parts carry information about the mass of the electrons and how fast they scatter.

Computing the optical conductivity needs a response function that keeps the electron interactions. Simple band estimates give the peak but miss the broad tail. Full many-body calculations capture both, but they are costly and are seldom checked against exact clusters.

The task is a solver that gives the optical conductivity and the Drude weight of a correlated lattice model over a frequency range. It should match exact cluster results, and should agree with a converged reference on lattices.

## Why it matters

Infrared spectroscopists use these curves to test whether a model explains their data. A solver that gives both the peak and the tail lets them check a model against the full measured spectrum, not only one feature.

## The benchmark

Status: **needed**.

Reference data come from exact optical response on a 12-site Hubbard cluster, and from a converged reference on a 2D lattice. The benchmark uses model parameters fixed after the code is frozen, and a second lattice held back for the final check. The harness reports the optical conductivity error, the Drude weight error, and the scan time on one reference node.

## What exists today

Band-based optical conductivities are standard and fast, but they miss the interaction tail. Many-body estimates exist for some models, with approximate self-energies that are not always tested. Consistent treatment of both the Drude peak and the tail on lattices is less common.

## Where to start

- Reproduce the exact cluster optical conductivity for a small Hubbard cluster.
- Compare a band-based estimate, and see where the tail is missing.
- Add a self-energy from a standard approximation, and check it against the cluster.
- Extend to a 2D lattice, and compare the Drude weight with a converged reference.

## What counts

Meeting the cluster and lattice targets earns full credit. A solver that matches the cluster result over the full frequency range earns partial credit.
