---
id: stm-tunnelling-spectra-simulator
title: A simulator of scanning tunnelling spectra for correlated lattices
short: A simulator that predicts the tunnelling spectrum an STM tip would measure above a correlated lattice, including the effect of impurities.
field: quantum-matter
tags:
- stm
- tunnelling spectroscopy
- local density of states
- impurity
- correlated electrons
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: STM maps could be read against a lattice model, which would separate impurity states from intrinsic electronic structure.
target:
- metric: Local density of states vs exact diagonalization on a 12-site cluster with an impurity, relative error over energy
  goal: ≤ 3 %
- metric: Position of an impurity-induced peak vs the exact cluster result, absolute error
  goal: ≤ 5 meV
- metric: Wall time for a 100 × 100 spatial map of spectra on a 64 × 64 lattice, one 64-core CPU node
  goal: ≤ 2 h
compute: Local spectral functions at many sites, with a Green's function calculation for an impurity embedded in a lattice. One CPU node is enough for maps.
starting_points:
- name: TRIQS
  url: https://triqs.github.io/
  note: Open many-body toolkit with Green's function tools that the simulator can use.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A scanning tunnelling microscope measures the local density of states at its tip, as a function of the bias voltage. Around a single impurity or defect, the spectrum changes in ways that show the local electronic structure. In correlated materials, these changes can reveal hidden order or local interactions.

Simulating a tunnelling spectrum requires the local spectral function at many sites, with the impurity included, and then the tip signal. The impurity must be treated in a way that keeps the local interactions, and the lattice must be large enough that its own features do not dominate.

The task is a simulator that takes a correlated lattice model with an impurity, and gives the local spectrum and spatial maps. It should agree with exact cluster results on small systems and should converge with lattice size.

## Why it matters

Experimentalists who study defects and local order in correlated materials need simulated spectra to read their maps. A simulator makes it possible to test whether an impurity signal fits a given model.

## The benchmark

Status: **needed**.

Reference data come from exact diagonalization of a 12-site cluster with an impurity, where the local spectra are known exactly. The benchmark uses impurity strengths and positions fixed after the simulator is frozen, and a second set held back for the final check, on a 64 by 64 lattice with a converged reference. The harness reports the local spectrum error, the impurity peak position error, and the map time on one reference node.

## What exists today

Local spectra for impurities in lattice models are computed in several groups, usually with embedding or cluster methods. Maps over many sites are less common. Agreement between codes on the same impurity model is seldom tested directly.

## Where to start

- Compute the local spectrum of an impurity in a 12-site cluster, and check it against exact diagonalization.
- Add the lattice around the impurity with a simple embedding, and check the impurity peak.
- Build a spatial map on a small lattice, and test convergence with size.
- Run the 64 by 64 map and report the time.

## What counts

Meeting the cluster and impurity peak targets on the held-out impurity positions earns full credit. A simulator that matches the cluster result for one impurity earns partial credit.
