---
id: anharmonic-partition-function-transition-states
title: Anharmonic partition functions for rate-determining transition states
short: A correction to the statistical sums that set a reaction rate, accounting for the fact that real molecular vibrations are not perfect springs.
field: chemistry
tags:
- partition function
- anharmonicity
- transition states
- rate constants
- thermochemistry
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Rate constants at high temperature, where anharmonic effects matter most, could be computed without the harmonic approximation that most codes use.
target:
- metric: Mean absolute error in log10 of rate constants at 1000 to 2000 K versus experimental rate data for held-out reactions
  goal: ≤ 0.2 log10 units
- metric: Error in the anharmonic vibrational partition function at 1000 K versus a converged vibrational reference on held-out small molecules and transition states
  goal: ≤ 2%
- metric: Wall time for the anharmonic correction of a 12-atom transition state, one 8-core CPU node, given the potential energy surface
  goal: ≤ 2 h
compute: A few CPU-months to implement and test the correction. Each test case needs a set of anharmonic energy evaluations on a grid of displacements.
starting_points:
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library with vibrational and structure tools that the displacement grids can use.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Rate constants are built from partition functions, which count the ways that a molecule can store energy in its motions. Most calculations treat each vibration as a harmonic spring, which is a good approximation near the bottom of the energy well but fails at high temperature and for floppy modes. At high temperature the error can reach a factor of several.

The problem is to build an anharmonic correction to the partition functions of reactants and transition states that is accurate at high temperature and affordable for molecules of around 12 atoms. The correction must match converged vibrational references on held-out species, and it must improve the rates for held-out reactions measured at high temperature.

Such a correction would make high-temperature rates much more reliable for combustion modelling.

## Why it matters

Combustion modellers rely on high-temperature rate constants for ignition and flame speed. On day one, a modeller could correct the rates for a few key steps in a flame mechanism and see whether the predicted flame speed moves.

## The benchmark

Status: **needed**.

Reference vibrational partition functions come from converged calculations on small molecules and transition states, and reference rates come from experimental high-temperature measurements, both collected before the correction is frozen. A held-out set of species and reactions is chosen once by the benchmark keepers and kept out of tuning. The harness reports partition function and rate errors, and times one correction on one 8-core node.

## What exists today

Anharmonic corrections are available in several kinetics studies and in some codes, usually for stable molecules. Transition state anharmonicity is harder to treat, because the reaction coordinate is soft and the grids are costly. Harmonic approximations remain common, with errors of a factor of several at high temperature for floppy modes.

## Where to start

Start with a small molecule whose converged vibrational partition function is published. Build displacement grids along each normal mode, fit the anharmonic energies, and compare the partition function at 1000 K. Extend to a transition state with a soft mode, and test the rate against a known high-temperature measurement. Check the grid convergence before the held-out test.

## What counts

A submission meets the target if held-out partition functions agree within 2% at 1000 K, high-temperature rate errors are within 0.2 log10 units, and the correction for a 12-atom transition state takes two hours or less on one 8-core node. Partial credit goes to a correction for stable molecules and to a validated soft-mode treatment on one reaction.
