---
id: reduced-basis-emulator-deformed-mean-field
title: Reduced-basis emulator for deformed mean-field solutions
short: A fast stand-in for slow deformed mean-field calculations, which gives energies and densities for new functional parameters.
field: nuclear
tags:
- emulator
- reduced-basis
- mean-field
- deformation
- surrogate-model
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Sweeps over functional parameters, which now need many full solutions, could run in a few minutes, and fits could include deformed nuclei at no extra cost.
target:
- metric: Emulated total energy vs. full mean-field solution, held-out functional parameters, deformed nuclei with A = 24 to 240
  goal: ≤ 50 keV
- metric: Time for 10⁴ emulator evaluations after training, one laptop CPU
  goal: ≤ 2 min
- metric: Fraction of held-out points where the stated error bar covers the full result
  goal: ≥ 95%
compute: Training needs a few hundred full mean-field runs on a CPU node. Evaluation then runs on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Calibrating a functional, or studying how its predictions change, means solving the mean-field equations many times for different parameters. For deformed nuclei each solution is costly, so the number of parameter sets that can be tested is small. Reduced-basis methods build a small set of solutions from full runs and interpolate between them. Such emulators are common in other fields, but they are seldom applied to deformed mean-field solutions. The problem asks for an emulator that predicts energies and densities across a set of parameters, picks its own training points, and gives an error bar that can be trusted.

## Why it matters

Teams that calibrate functionals or run uncertainty studies on deformed nuclei would use it to test many parameter sets quickly. On day one, a user trains it on a set of nuclei and runs a sweep over functional parameters.

## The benchmark

Status: **needed**.

Reference values are full mean-field solutions for the same nuclei and parameters, from the same code. The benchmark fixes the training strategy and budget before the freeze. A held-out set of parameter points, chosen by the benchmark keepers after the freeze, is used for the final test. The harness reports energy errors, error-bar coverage, and evaluation time on a laptop CPU.

## What exists today

Emulators for spherical nuclei and for some global observables have been built and tested. Their accuracy for deformed solutions is less well documented, and the deformed minimum can change with the parameters, which complicates interpolation. Most studies still run full calculations for each parameter set, and open emulator tools for mean-field codes are rare.

## Where to start

Choose a set of about ten deformed nuclei and a small functional, and run full solutions at a few parameter sets. Build a reduced basis from these solutions, and check the error as the basis grows. Add a greedy rule that picks the next training point where the error estimate is largest. Track the minimum shape along each parameter path, and flag points where the shape changes. Compare with a plain interpolation on the same budget.

## What counts

The target is met when the emulator is within 50 keV on held-out parameter points, its error bars cover the full results in at least 95% of cases, and evaluation is quick. Partial credit goes to an emulator for spherical nuclei, or to one that meets the accuracy goal for a single deformed nucleus.
