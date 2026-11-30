---
id: multi-orbital-nrg-impurity-solver
title: A multi-orbital numerical renormalization group solver
short: A solver for a single correlated atom with several orbitals, accurate at very low temperatures where many methods fail.
field: quantum-matter
tags:
- numerical-renormalization-group
- impurity-solver
- dmft
- low-temperature
- orbitals
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could study the lowest-temperature behaviour of correlated materials, such as heavy-fermion and multi-orbital metals, inside DMFT with much better reliability.
target:
- metric: Low-energy spectral function of a 3-orbital Anderson impurity model, against a reference QMC or DMRG result, maximum relative error
  goal: ≤ 2%
- metric: Wall time for one impurity solve with 3 orbitals and 10⁻⁴ of bandwidth as the lowest scale, one 32-core CPU node
  goal: ≤ 6 h
- metric: Spin and orbital susceptibility at the lowest reached temperature, against the Bethe-ansatz result for a single-orbital case
  goal: ≤ 1%
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few CPU-days per parameter point on one multi-core node. Multi-orbital cases need more memory than single-orbital ones.
starting_points:
- name: TRIQS
  url: https://github.com/TRIQS/triqs
  note: An open many-body toolkit where a new solver can plug into DMFT loops.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The numerical renormalization group, or NRG, is a method for impurity problems. It treats one magnetic or correlated site coupled to a sea of electrons. It works by mapping the problem onto a chain and solving it step by step over energy scales, from high to low. For a single orbital it is extremely accurate at low temperature.

Real materials have several orbitals per atom, and each orbital adds a new direction in the chain. The number of states grows very fast, and simple truncation loses accuracy. Most open implementations are limited to one orbital or to small cases.

The task is to write a multi-orbital NRG solver that stays accurate at low energies for three or more orbitals. It must also plug into a DMFT loop, so that its output can be used directly as an impurity solver.

## Why it matters

Theorists studying heavy-fermion metals and multi-orbital compounds would use it on day one to get low-temperature answers that DMFT codes using other solvers cannot reliably reach.

## The benchmark

Status: **needed**.

Reference results come from a trusted quantum Monte Carlo or density-matrix renormalization group calculation on the same impurity model at accessible temperatures, and from the exact Bethe-ansatz solution for single-orbital limits. The benchmark keepers choose the held-out parameter sets after the code is frozen. Reference hardware is one 32-core CPU node. The harness reports spectral errors, run time and the susceptibility checks.

## What exists today

Single-orbital NRG is well developed, and several open codes handle it. Multi-orbital NRG exists in some research codes, but these are often limited to a few orbitals or to special symmetric cases. Accurate low-temperature results for three or more orbitals are costly and are mostly produced by specialist groups.

## Where to start

Start from a single-orbital NRG code and check it against the Bethe-ansatz susceptibility. Add a second orbital with the same symmetry and compare against QMC at moderate temperature. Use symmetry labels, such as spin and orbital quantum numbers, to cut the state space. Then add the third orbital and the spin-orbit term, and check the low-energy spectrum at each step.

## What counts

Meets the target if all three accuracy lines hold on held-out parameter sets with three orbitals and the time line is met. Partial credit goes to exact agreement on single-orbital cases and to a two-orbital solver that matches QMC within the spectral target.
