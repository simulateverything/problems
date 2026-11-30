---
id: open-master-equation-pressure-dependent-rates
title: Open master equation solver for pressure-dependent rates
short: An open, fast solver for the equations that give a reaction's rate at different pressures, where collisions decide how fast molecules react.
field: chemistry
tags:
- master equation
- pressure dependence
- unimolecular rates
- kinetics
- open source
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Pressure-dependent rate constants for unimolecular steps could be computed in minutes by any group, instead of relying on a few closed codes.
target:
- metric: Mean absolute error in pressure-dependent rate constants versus a converged reference master equation solution, on held-out unimolecular reactions across 0.01 to 100 bar and 300 to 2000 K
  goal: ≤ 0.2 log10 units
- metric: Agreement with reference fall-off curves for held-out reactions, measured as the largest deviation in log10 rate over the pressure range
  goal: ≤ 0.3 log10 units
- metric: Wall time for one master equation solution with 500 energy grains, one 8-core CPU node
  goal: ≤ 5 min
compute: A few CPU-weeks to implement and test the solver. Reference solutions for the test set take hours on one node.
starting_points:
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library with structure and energy tools for setting up reaction inputs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A molecule formed by a reaction can break apart again, and at low pressure it needs a collision to shed or gain energy before it can react. The rate constant therefore depends on pressure, and it has to be found by solving a large set of coupled equations for the population of each energy level. Solving these equations is standard, but many solvers are closed or hard to set up.

The problem is to build an open solver that takes the energy levels of the molecule and its transition states, together with a collision model, and returns pressure-dependent rate constants that match converged reference solutions on held-out reactions. The solver must be fast enough for routine use and easy to run from a standard input.

An open solver would let any kinetics group compute fall-off curves for its own mechanisms.

## Why it matters

Combustion and atmospheric modellers need pressure-dependent rates for every unimolecular step in a mechanism. On day one, a modeller could compute the fall-off curve for a new fuel radical and feed it into a mechanism for ignition.

## The benchmark

Status: **needed**.

Reference solutions come from converged master equation calculations on published unimolecular reactions, produced before the solver is frozen. A held-out set of reactions is chosen once by the benchmark keepers and kept out of development. The harness compares the rate constants over the pressure and temperature range, and times one solution with 500 energy grains on one 8-core CPU node.

## What exists today

Several master equation solvers exist, including closed codes used by combustion groups and open tools with narrower scope. Open tools often lack the full set of rate options or are slow for large energy grids. Agreement between codes is generally good once the inputs match.

## Where to start

Start with a single reaction that has a published converged fall-off curve and build a solver for a simple energy-transfer model. Compare the rate constants at several pressures. Add the full collision model and test on a second reaction. Then tune the energy grid to meet the time target, and check that the grid choice does not change the answer.

## What counts

A submission meets the target if held-out rate constants are within 0.2 log10 units of reference over the full range, with a 500-grain solution in 5 minutes or less on one 8-core node. Partial credit goes to a solver that matches one reference fall-off curve and to a grid-convergence test on the held-out set.
