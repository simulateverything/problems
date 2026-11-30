---
id: chiral-eft-truncation-error-model
title: Truncation-error model for chiral EFT predictions
short: A tool that estimates how far a nuclear force prediction could be off because the expansion was cut short.
field: nuclear
tags:
- truncation-error
- chiral-eft
- uncertainty-quantification
- nuclear-forces
- order-by-order
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Users would attach a truncation error to every chiral prediction, which makes differences between orders meaningful and stops overconfident claims about fits.
target:
- metric: Ratio of observed errors to predicted truncation bands for held-out observables at each order, nucleon-nucleon scattering
  goal: Between 0.5 and 2 for ≥ 90% of points
- metric: Time to produce bands for one observable on a grid of energies, one laptop CPU
  goal: ≤ 1 min
- metric: 'Test: bands are reproduced from the stored order-by-order results with no hidden inputs'
  goal: Pass
compute: Cheap. Only the predictions at each order are needed, which codes already produce. Runs on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Chiral effective field theory organizes nuclear forces into orders. Each order adds smaller corrections, and the series is cut off at some point. The cut-off introduces an error that is usually not stated, and many fits give results with spreads far too narrow. Physicists have proposed rules that build a truncation band from the size of the terms that were kept. These rules are simple, but they are used in different ways by different groups. The problem asks for a tool that takes the order-by-order results for an observable, builds a truncation error model with a stated set of assumptions, and checks it on held-out data. It should be clear about where the model fails.

## Why it matters

Theorists who compare chiral interactions would use the bands to judge whether two predictions differ beyond the expected error. On day one, a user passes in order-by-order results and gets a band for each observable.

## The benchmark

Status: **needed**.

Reference data are public nucleon-nucleon scattering observables, with the order-by-order predictions from a published chiral interaction. The benchmark fixes a set of observables and energies before the freeze. A held-out set of observables and energies, chosen by the benchmark keepers after the freeze, is used for the coverage test. The harness compares observed errors with the predicted bands and reports the ratio distribution and run time on a laptop CPU.

## What exists today

Several groups use simple rules for truncation bands, based on the size of the order-by-order changes. These rules work reasonably for many observables, but the choice of scale and the handling of low-energy points differ between groups. Bayesian models of the truncation error exist and give a more careful account, at the price of more assumptions. No open tool gives both approaches in one place with a test of coverage.

## Where to start

Gather the order-by-order predictions for a few observables from a published interaction. Build the simplest band from the size of the last kept term, and check how often the band covers the next order. Then add a Gaussian-process model for the truncation error, and compare the two. Use the held-out next-order data to see which model gives the better coverage. Write the tool so it reads a plain table, and report the assumptions in the output.

## What counts

The target is met when the ratio test holds for at least 90% of held-out points, the bands are fast to produce, and the run is reproducible. Partial credit goes to a correct band for one observable, or to a tool that clearly reports when the simple rule fails.
