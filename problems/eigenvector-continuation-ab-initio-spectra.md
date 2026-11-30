---
id: eigenvector-continuation-ab-initio-spectra
title: Eigenvector continuation emulator for ab initio spectra
short: A fast stand-in for slow ab initio nuclear calculations that gives the energies of a nucleus for many sets of forces.
field: nuclear
tags:
- emulator
- eigenvector-continuation
- ab-initio
- spectra
- surrogate-model
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Fitting and uncertainty studies that need thousands of ab initio runs could finish in an afternoon, with the full calculation spot-checked at a few points.
target:
- metric: Emulator error vs. full calculation, ground and first excited state energies, held-out interactions, nuclei with A = 4 to 16
  goal: ≤ 0.2 MeV
- metric: Time for 10⁴ emulator evaluations after training, a laptop CPU
  goal: ≤ 1 min
- metric: Fraction of held-out points where the stated error bar covers the full result
  goal: ≥ 95%
compute: Training needs a few dozen full calculations of the chosen nucleus, each run on a CPU cluster. Evaluation then runs on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some ab initio questions need the same nucleus solved for many versions of the forces. Each full solve is costly, so these studies are usually limited to a handful of runs. Eigenvector continuation builds a small basis from full solutions at a few points. It then predicts the energy at new points by solving a small matrix problem. It can be very accurate for light nuclei when the training points are well chosen. The problem asks for a general emulator that works for ground and excited states, picks its training points automatically, and gives an honest error bar at each prediction. It should work with several interaction families and say when a prediction is outside its range.

## Why it matters

Groups that fit forces or study uncertainties would use it to run large parameter sweeps that are too costly with the full solver. On day one, a user trains it on one nucleus and runs a sweep over interaction parameters.

## The benchmark

Status: **needed**.

Reference values are full ab initio calculations for the same nucleus and interaction, run with an established code and the same basis. The benchmark fixes a set of training strategies and training budgets before the freeze. A held-out set of interaction parameter points, chosen by the benchmark keepers after the freeze, is used for the final test. The harness reports energy errors, error-bar coverage, and evaluation time on a laptop CPU.

## What exists today

Eigenvector continuation has been applied to light nuclei and simple models, and it gives excellent results there with few training points. Its performance for heavier nuclei and for excited states is less well studied. Most published uses are hand-built workflows for one system. No widely used open package picks points, checks errors, and works across codes. Gaussian-process and polynomial emulators are also used, but they usually need more full runs for the same accuracy.

## Where to start

Start with a light nucleus, such as helium-4, where the full solver is cheap, and build the eigenvector continuation basis from a few solutions. Check how the error falls as you add training points. Then add a greedy rule that picks the next point where the error estimate is largest. Test the excited states separately, since they may need their own basis. Once the method works, scale to heavier nuclei, and compare with a Gaussian-process emulator using the same number of full runs.

## What counts

The target is met when the emulator meets the energy and coverage goals on held-out points for the test nuclei, and the evaluation time is met. Partial credit goes to ground-state results for light nuclei, or to an emulator that meets the accuracy goal for one interaction family.
