---
id: wannier-electron-phonon-interpolation-speedup
title: A faster Wannier interpolation of electron-phonon couplings
short: A method that interpolates electron-phonon couplings across the Brillouin zone from a coarse grid, so that superconductivity calculations need far fewer expensive steps.
field: quantum-matter
tags:
- electron-phonon
- wannier-interpolation
- superconductivity
- dense-grid
- speedup
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Superconductivity calculations could move from a few materials per month to a few per day, since the dense-grid step would no longer dominate the cost.
target:
- metric: Isotropic electron-phonon coupling constant λ for 20 test materials, against a converged dense-grid reference, relative error
  goal: ≤ 1%
- metric: Logarithmic average phonon frequency for the same 20 materials, against the same reference, relative error
  goal: ≤ 1%
- metric: Wall time for the dense-grid interpolation of one material on a 10⁶-point grid, one 32-core CPU node
  goal: ≤ 30 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: Coarse-grid density functional perturbation data takes hours per material. The interpolation itself takes minutes on one node.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: The open density functional code that produces the coarse-grid phonon and electron data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Predicting the critical temperature of a conventional superconductor needs the electron-phonon coupling on a very dense grid of momenta. Computing it directly on that grid is costly. Wannier interpolation gets the dense-grid values from a coarse calculation by fitting smooth localised functions to the band and coupling data.

The interpolation is accurate only when the coarse grid captures the relevant features, such as sharp Fermi surface pockets. Missing features give errors that are small in some properties and large in others, so the result needs checking against a dense-grid calculation.

The task is to write an interpolation method that gives the electron-phonon coupling on a dense grid from a coarse one, with a stated accuracy and a large reduction in cost. It must match the converged dense-grid values on held-out materials.

## Why it matters

Groups screening many conventional superconductors would use it on day one to get reliable coupling constants for each candidate without running the most expensive step on every compound.

## The benchmark

Status: **needed**.

Converged dense-grid calculations on 20 test materials give the reference coupling constants and frequencies. The benchmark keepers choose a held-out set of materials after the method is frozen, and the reference values come from the dense-grid runs with the same settings. Reference hardware is one 32-core CPU node. The harness reports the coupling and frequency errors and the run time.

## What exists today

Wannier interpolation of electron-phonon coupling is implemented in open codes and is the standard way to reach dense grids. Its accuracy is good for simple metals and less certain for materials with small pockets or strong anharmonicity. Benchmarks on large held-out sets are not common.

## Where to start

Run the coarse-grid calculation for one simple metal and interpolate to a dense grid. Compare the coupling constant with a converged dense-grid run. Add a check for missing Fermi surface pockets, and refine the coarse grid where the check fails. Then run the held-out materials with fixed settings and report the errors.

## What counts

Meets the target if the coupling, frequency and time lines hold on the held-out materials. Partial credit goes to a coupling constant within 2% for simple metals and to a pocket-detection check that flags the cases with large errors.
