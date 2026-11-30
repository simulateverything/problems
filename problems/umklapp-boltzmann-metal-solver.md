---
id: umklapp-boltzmann-metal-solver
title: A Boltzmann solver with electron-electron umklapp collisions
short: A solver that predicts the resistance of a clean metal when electrons collide with each other and the crystal lattice takes up momentum.
field: quantum-matter
tags:
- umklapp
- boltzmann
- electron-electron scattering
- resistivity
- transport
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Resistivity of very clean metals, where electron collisions dominate, could be predicted from the band structure, not fitted to data.
target:
- metric: Resistivity vs exact Boltzmann collision integral on a 2D square lattice model, relative error over temperature
  goal: ≤ 5 %
- metric: Resistivity vs a converged reference Monte Carlo solver, same model, relative error at three temperatures
  goal: ≤ 5 %
- metric: Wall time for a temperature scan of 20 points on a 512 × 512 k-grid, one H100 GPU
  goal: ≤ 2 h
compute: Four-particle collision integrals on a dense momentum grid, which are the expensive part. A GPU is needed for the full grid.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Source of realistic band structures for a material-specific version of the solver.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a clean metal, electrons collide with each other as well as with impurities and vibrations. A collision that passes momentum to the crystal lattice, called umklapp, is the main reason a clean metal has finite resistance. Its size depends on the band shape and on the temperature in a way that is hard to predict.

Computing this needs the Boltzmann equation with electron-electron collisions, which involve four particles. The collision integral is costly on a fine grid, and simple relaxation-time estimates miss the structure that controls the result.

The task is a solver for the resistivity of a clean metal from electron-electron umklapp scattering, computed from the band structure. It should match a converged Monte Carlo reference and should be fast enough for temperature scans on a GPU.

## Why it matters

Researchers who study very clean metals, and who need to know their intrinsic resistance, use these estimates to see whether electron collisions explain the data. A fast solver lets them test many band models and temperatures.

## The benchmark

Status: **needed**.

Reference data come from a converged Monte Carlo solution of the Boltzmann equation for a square-lattice model, and from an exact collision integral on a coarse grid. The benchmark uses band parameters fixed after the code is frozen, and a second set of models held back for the final check. The harness reports the resistivity error at each temperature and the wall time for the scan on one reference GPU.

## What exists today

Monte Carlo solvers for the linearised Boltzmann equation are accurate and standard. They are slow for fine grids. Deterministic solvers exist but are costly for four-particle collisions, and few are validated across several band models.

## Where to start

- Start with a square-lattice model on a coarse grid, and reproduce the exact collision integral.
- Compare with a Monte Carlo reference, and find where the coarse grid fails.
- Move the collision integral to the GPU, and use symmetry to reduce the grid.
- Run the temperature scan on held-out band models.

## What counts

Meeting the resistivity targets on held-out models earns full credit. A solver that is correct on a coarse grid for one model earns partial credit.
