---
id: anisotropic-eliashberg-hydride-tc-solver
title: An anisotropic Eliashberg solver for hydride critical temperatures
short: A solver that turns phonon and electron data for a compressed hydride into a predicted superconducting transition temperature, using full momentum detail.
field: quantum-matter
tags:
- eliashberg
- hydrides
- critical-temperature
- electron-phonon
- superconductivity
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: High-pressure groups could rank candidate hydrides by predicted transition temperature before attempting a synthesis under extreme pressure.
target:
- metric: Predicted critical temperature for 12 measured hydrides at their measured pressures, against the reported measured values, mean relative error
  goal: ≤ 10%
- metric: Largest relative error on the same 12 hydrides
  goal: ≤ 25%
- metric: Wall time for one anisotropic Eliashberg solve on a Fermi-surface grid of 10⁶ points, one H100 GPU
  goal: ≤ 30 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: Electron-phonon input from a density functional perturbation calculation takes hours to days per structure. The solver itself takes minutes on one GPU.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: The open density functional and phonon code that produces the inputs for the electron-phonon step.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In conventional superconductors, electrons pair up because of their coupling to lattice vibrations. Eliashberg theory describes this pairing in detail, including how the coupling depends on the momentum of each electron. Compressed hydrides reach high transition temperatures this way, and the theory has been applied to them with good success.

The details matter. The result depends on how the phonon and electron data are sampled, how the Coulomb repulsion is treated, and how the solver is converged. Small choices can shift the predicted temperature by a large amount, and the effect grows at very high pressure.

The task is to build an anisotropic Eliashberg solver that takes electron-phonon data for a hydride and returns its critical temperature. It must match measured values on held-out hydrides and converge with the sampling grid.

## Why it matters

High-pressure experimentalists and theorists would use it on day one to pick which hydride compositions to test, saving the cost of attempts that the theory says will not superconduct well.

## The benchmark

Status: **needed**.

The reference is the measured critical temperature for hydrides at their reported pressures. The benchmark keepers choose 12 held-out hydrides after the solver is frozen, and the electron-phonon input for each is generated with a fixed workflow and settings. Reference hardware is one H100 GPU. The harness reports the mean and largest relative errors and the run time.

## What exists today

Anisotropic Eliashberg calculations for hydrides are published and have matched several measured values well. Results depend on the sampling, the Coulomb treatment and the pressure of the input structure, and these are often chosen case by case. An open solver with a documented workflow on held-out hydrides is not standard.

## Where to start

Reproduce the critical temperature of one well-studied hydride from its published electron-phonon input. Add a convergence test on the Fermi-surface and phonon grids. Fix the Coulomb treatment on a training set of hydrides, and then run the held-out set with the same settings. Record which cases are sensitive to the grid.

## What counts

Meets the target if the mean error, largest error and time lines hold on the held-out hydrides. Partial credit goes to a solver that reproduces one published hydride result within 10% and to a convergence study that shows the grid dependence.
