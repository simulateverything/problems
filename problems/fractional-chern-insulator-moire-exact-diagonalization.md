---
id: fractional-chern-insulator-moire-exact-diagonalization
title: Exact diagonalization for fractional Chern insulators in moiré bands
short: A tool that finds fractional Chern insulator states in a flat electron band of a moiré material, with the topology checked from the many-body state.
field: quantum-matter
tags:
- fractional-chern-insulator
- moire
- exact-diagonalization
- flat-bands
- topological-order
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Materials researchers could predict which moiré bands host fractional topological states, and what their gap and Hall response should be, before measuring them.
target:
- metric: Ground-state energy of a 6-electron fractional Chern insulator at 2/3 filling on a 6×3 moiré cluster, against a converged reference code, relative error
  goal: ≤ 0.1%
- metric: Ground-state degeneracy and Chern number checked on held-out clusters, against a converged reference, fraction correct
  goal: ≥ 90%
- metric: Wall time for one ground-state search on a 9-electron cluster, one 32-core CPU node with 256 GB memory
  goal: ≤ 24 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A large memory node for a day per cluster. Electron number and momentum sectors set the cost.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In some twisted two-dimensional materials, a flat electron band forms, and electrons in it can organise into fractional Chern insulators. These are the lattice analogue of fractional quantum Hall states, with no external magnetic field. Their existence depends on the band shape and the interaction, and it is an active experimental topic.

Exact diagonalization on small moiré clusters can show which many-body state is the ground state. The band must be projected correctly, and the momentum sectors must be handled with twisted boundary conditions. Small changes in the projection change the answer.

The task is to build an exact diagonalization tool for interacting electrons in a flat moiré band at fractional filling. It should find the ground state, check its degeneracy and topology, and match a converged reference on held-out clusters.

## Why it matters

Materials researchers studying moiré bands would use it on day one to predict whether a given filling and interaction gives a fractional Chern insulator, which guides which devices to make.

## The benchmark

Status: **needed**.

A converged reference from an independent exact code on 6-electron clusters gives the energy and topology reference. The held-out clusters and interaction strengths are chosen by the benchmark keepers after the tool is frozen, and their reference values come from the independent code. Reference hardware is one 32-core CPU node with 256 GB memory. The harness reports the energy error, the topology agreement and the run time.

## What exists today

Exact diagonalization of flat moiré bands is done in several research groups for model interactions, and it has guided experimental interpretation. Results depend on the projection and boundary conditions, and cluster sizes are small. Open tools with documented agreement on held-out clusters are limited.

## Where to start

Build the projected flat-band model on a small cluster and check the energy against a published reference. Add the twisted boundary conditions and confirm the ground-state degeneracy at 2/3 filling. Extend to 9 electrons, check the topology from the many-body state, and compare with the independent code on held-out clusters.

## What counts

Meets the target if the energy, topology and time lines hold on held-out clusters. Partial credit goes to an energy match on the 6-electron cluster and to a correct degeneracy on two held-out clusters.
