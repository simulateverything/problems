---
id: quantum-spin-ice-thermodynamics-solver
title: A solver for quantum spin ice thermodynamics
short: A numerical solver for quantum spin ice on a pyrochlore lattice that gives heat capacity and entropy, the quantities measured in experiments.
field: quantum-matter
tags:
- quantum-spin-ice
- pyrochlore
- thermodynamics
- emergent-photons
- frustrated-magnets
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Experimentalists could compare measured specific heat of rare-earth pyrochlores with a quantum model that includes emergent gauge fields.
target:
- metric: Specific heat as a function of temperature on a 16-site pyrochlore cluster, against exact diagonalization, relative error
  goal: ≤ 1%
- metric: Residual entropy per spin at the lowest reachable temperature, against a converged reference, absolute error
  goal: ≤ 0.01 k_B
- metric: Wall time for one specific heat curve on a 32-site cluster, one H100 GPU
  goal: ≤ 24 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: One GPU for a day per model point. Low temperatures need the most sampling.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Quantum spin ice is a pyrochlore magnet where the spins are frustrated in a way that leaves behind an emergent gauge field. Its excitations can behave like photons, and the material's heat capacity and entropy carry the signature. Measured specific heat on rare-earth pyrochlores is a key test of these ideas.

Quantum effects are strong, and the usual classical approximations fail to match the low-temperature data. Monte Carlo can handle some cases, but the sign problem appears when the quantum terms are included, and exact methods are limited to small clusters.

The task is to write a solver for quantum spin ice on the pyrochlore lattice that gives specific heat and residual entropy, checked against exact results on small clusters and against a converged reference on the 32-site cluster.

## Why it matters

Experimental groups measuring heat capacity of pyrochlore materials would use it on day one to test whether a quantum spin ice model fits their data at low temperature.

## The benchmark

Status: **needed**.

Exact diagonalization on a 16-site pyrochlore cluster gives the reference specific heat. The 32-site residual entropy is compared with a converged result from an independent code on held-out exchange parameters chosen by the benchmark keepers after the solver is frozen. Reference hardware is one H100 GPU. The harness reports the specific heat error, the entropy error and the run time.

## What exists today

Quantum spin ice has been studied with exact diagonalization on small clusters and with a range of approximate methods. Residual entropy and specific heat on larger clusters are hard to get without a sign problem, and results depend on the model parameters. Open solvers with documented benchmarks for this model are limited.

## Where to start

Build the 8-site pyrochlore cluster and check the specific heat against exact diagonalization. Add the 16-site cluster and confirm the residual entropy against the known value for the classical limit. Move to 32 sites, scan temperature down to the lowest reachable value, and compare with the independent code on the held-out parameters.

## What counts

Meets the target if the specific heat, residual entropy and time lines hold on held-out parameters. Partial credit goes to exact agreement on a 16-site cluster and to a 32-site specific heat curve within 3% of the reference at one temperature.
