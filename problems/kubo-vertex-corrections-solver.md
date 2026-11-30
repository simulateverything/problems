---
id: kubo-vertex-corrections-solver
title: A Kubo conductivity solver with vertex corrections for strange metals
short: A solver that computes the electrical conductivity of a strongly interacting metal, including the effects of electrons scattering off each other.
field: quantum-matter
tags:
- kubo formula
- vertex corrections
- strange metal
- conductivity
- correlated electrons
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Theory could give conductivity curves that compare directly with measured resistivity of strange metals, not only rough estimates.
target:
- metric: dc conductivity vs exact diagonalization of a 16-site Hubbard cluster with its Kubo response, relative error
  goal: ≤ 5 %
- metric: Resistivity vs temperature for a 2D lattice model, vs a converged reference, max relative error over the range
  goal: ≤ 5 %
- metric: Wall time for a full resistivity curve of 30 temperature points, one H100 GPU
  goal: ≤ 12 h
compute: Many-body correlation functions on a momentum grid and frequency grid, with vertex corrections solved self-consistently. Large lattice runs need a GPU and reference runs need a CPU cluster.
starting_points:
- name: TRIQS
  url: https://triqs.github.io/
  note: Open many-body toolkit with tools for Green's functions and response functions.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In an ordinary metal, electrons scatter mainly off impurities and vibrations, and the resistivity follows simple rules. Strange metals do not follow those rules. Their resistivity rises almost linearly with temperature over a wide range, and many theories say the electron scattering itself, through many-body effects, is the cause.

Computing conductivity in such a metal needs the Kubo formula with vertex corrections, which account for how the electron that carries current is scattered by other electrons. Getting these corrections right is hard, and simple approximations can change the answer by large factors.

The task is a solver that gives the conductivity and resistivity of a strongly interacting lattice model, with vertex corrections included. It should be checked on clusters where exact results exist, and should agree with a converged reference on larger lattices.

## Why it matters

Researchers who study strange metals need to know whether a proposed mechanism gives the observed resistivity. A solver that handles vertex corrections gives a direct comparison, and shows which approximations are safe.

## The benchmark

Status: **needed**.

Reference data come from exact diagonalization of a 16-site Hubbard cluster, where the Kubo response is computed exactly, and from a converged reference method on a 2D lattice. The benchmark uses model parameters fixed after the code is frozen, plus a second lattice size held back for the final check. The harness reports the conductivity error on the cluster, the resistivity error across temperature, and the wall time on one reference GPU.

## What exists today

Kubo calculations with simple self-energies are common and easy to run. Vertex corrections are harder, and most published work uses approximations whose error is not well bounded. Exact clusters give reliable answers only for very small systems, and the temperature range where strange-metal behaviour shows is hard to reach on a lattice.

## Where to start

- Reproduce the exact cluster conductivity for a 12-site cluster, including the current vertex.
- Add the simplest vertex correction, and see how it changes the answer against the exact result.
- Move to a 2D lattice with a reference method, and find where the approximation fails.
- Build the temperature scan, and check the resistivity against the reference.

## What counts

Meeting the cluster accuracy and the lattice resistivity targets earns full credit. A correct solver for the cluster, with vertex corrections and honest error bounds, earns partial credit.
