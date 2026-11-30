---
id: determinant-qmc-anderson-lattice
title: Determinant quantum Monte Carlo for the Anderson lattice
short: A Monte Carlo code for a lattice of local moments coupled to mobile electrons, which is the standard model for heavy-fermion metals.
field: quantum-matter
tags:
- anderson-lattice
- heavy-fermions
- determinant-qmc
- monte-carlo
- kondo
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could test how the heavy-fermion state forms at finite temperature in a model that Monte Carlo can treat without a sign problem.
target:
- metric: Local moment and hybridisation-induced gap on a 6×6 Anderson lattice, against a converged reference, relative error
  goal: ≤ 2%
- metric: Static spin susceptibility at the lowest reached temperature, against a converged reference on a 4×4 lattice, relative error
  goal: ≤ 3%
- metric: Wall time for one 6×6 run at the target temperature and statistical error 0.2%, one 32-core CPU node
  goal: ≤ 48 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few CPU-days per parameter point on one node. Low temperatures need the most sweeps.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Anderson lattice has localised magnetic electrons on each site, coupled to a band of mobile electrons. It is the standard model for heavy-fermion metals, where the moments are screened at low temperature. Its phase diagram is still debated, and the answers depend on the method used.

Determinant quantum Monte Carlo can treat this model at finite temperature when the sign problem is absent, but the number of auxiliary fields grows with the number of orbitals. Small changes in the setup can move the transition temperature.

The task is to write a determinant Monte Carlo code for the Anderson lattice that runs on 6×6 lattices, gives the local moment and gap, and reaches the susceptibility target at the lowest temperature in the held-out set.

## Why it matters

Theorists modelling heavy-fermion metals would use it on day one to test a phase picture at finite temperature, where mean-field theories give different answers.

## The benchmark

Status: **needed**.

A converged reference comes from an independent Monte Carlo or exact code on 4×4 and 6×6 lattices at the same parameters. The benchmark keepers choose held-out temperatures and hybridisation strengths after the code is frozen, and they run them with the reference code. Reference hardware is one 32-core CPU node. The harness reports the moment and gap errors, the susceptibility error and the run time.

## What exists today

Determinant methods for the Anderson lattice have been used in research codes, mostly for small lattices and special parameter sets. Finite-temperature results on larger lattices are costly, and the sign problem appears away from the symmetric case. Open codes with documented benchmarks for this model are limited.

## Where to start

Reproduce the local moment on a 2×2 Anderson lattice against exact diagonalization. Extend to 4×4 and compare with the independent code at one temperature. Scan the temperature and check the susceptibility at the lowest point. Then move to 6×6 and run the held-out parameters.

## What counts

Meets the target if the moment, susceptibility and time lines hold on held-out parameters. Partial credit goes to exact agreement on a 2×2 lattice and to a 4×4 result within the moment target.
