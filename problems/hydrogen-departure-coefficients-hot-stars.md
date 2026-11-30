---
id: hydrogen-departure-coefficients-hot-stars
title: Fast hydrogen non-equilibrium solver for hot-star spectra
short: A quick way to get the hydrogen lines of hot stars right, when hydrogen atoms depart from thermal balance.
field: astrophysics
tags:
- hydrogen-lines
- non-lte
- hot-stars
- departure-coefficients
- spectroscopy
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Temperatures and gravities of hot stars could be read from hydrogen lines with the departures from equilibrium included, not corrected by eye.
target:
- metric: Hydrogen Balmer line profiles vs a full non-LTE reference, A and B stars, 3500 Å to 6600 Å
  goal: ≤ 1% in equivalent width
- metric: Derived effective temperature from synthetic Balmer profiles, bias vs input
  goal: ≤ 100 K
- metric: Time to solve the hydrogen populations for one model, one CPU core
  goal: ≤ 1 s
compute: A few CPU-hours on a laptop per model atmosphere. Grids need a cluster for a few days.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In hot stars, the hydrogen atoms are not in thermal balance with the radiation. Light from the outer layers pulls the population of excited levels away from equilibrium, and the Balmer lines change shape as a result. Temperatures and gravities read from the lines are biased if this is ignored. Full non-equilibrium solutions exist but are slow, so grids often use approximate corrections. The task is to build a fast solver for the hydrogen populations and the line profiles that reproduces a full calculation to a tight tolerance across the range of A and B stars. The solver should give a temperature that agrees with the full calculation within a small bias.

## Why it matters

Analyses of hot stars, including those in clusters that date stellar populations, use the Balmer lines to set temperatures and gravities. A fast accurate solver removes a source of bias from these analyses.

## The benchmark

Status: **needed**.

The reference is a full non-equilibrium calculation of hydrogen for model atmospheres spanning A and B star parameters. A test set of atmospheres, chosen after the solver is frozen, covers temperature and gravity values not used in calibration. The harness reports equivalent width and profile errors, the temperature bias from synthetic spectra, and solve time on one CPU core.

## What exists today

Full non-LTE hydrogen calculations are published and used for detailed analyses. They take hours per model. Grids of hot-star atmospheres often use approximate departure coefficients, and the errors of these approximations are known to grow for hotter and lower-gravity stars.

## Where to start

Begin with one model atmosphere of an A star. Solve the level populations with a reduced atom of a few levels and compare the Balmer profiles with the full reference. Add levels until the equivalent widths converge. Check the temperature bias on synthetic spectra before extending to B stars.

## What counts

Meeting the target means matching the full non-LTE Balmer profiles to 1% in equivalent width and a temperature bias below 100 K, with one solve in one second on a CPU core. Partial credit goes to a solver that meets the target for A stars alone.
