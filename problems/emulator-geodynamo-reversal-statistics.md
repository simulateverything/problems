---
id: emulator-geodynamo-reversal-statistics
title: Emulator for geodynamo field reversal statistics
short: A fast stand-in for slow core simulations that predicts how often a planet's magnetic field flips.
field: earth
tags:
- surrogate-model
- dynamo
- reversals
- emulator
- uncertainty
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could test many core-physics assumptions against the paleomagnetic record in an afternoon instead of years of supercomputer time.
target:
- metric: Reversal rate and dipole-fraction distributions vs. held-out full dynamo runs, Kolmogorov–Smirnov distance
  goal: ≤ 0.1
- metric: Relative error of mean dipole moment on held-out parameter sets, vs. full dynamo runs
  goal: ≤ 10 %
- metric: Time to evaluate 10⁴ parameter sets, one 64-core CPU node
  goal: ≤ 1 hour
compute: The main cost is generating the training set of full dynamo runs, which takes hundreds of runs on a cluster. Once trained, the emulator runs on a laptop.
starting_points:
- name: MagIC
  url: https://github.com/magic-sph/magic
  note: Open dynamo code that can generate the training runs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A dynamo model that runs for thousands of years of simulated time is expensive for each parameter choice. Scientists want to know how often the field flips and how strong it is between flips. That requires many runs with different core settings, and most of the cost sits in the few runs that matter.

An emulator is a cheap statistical model trained on a set of full simulations. It learns how reversal rate and field strength depend on parameters such as rotation rate and the heat flowing out of the core. Once trained, it can estimate results for new settings in milliseconds. The hard part is making it accurate where full runs are sparse, and making its error bars honest.

The ask is an emulator, with trained weights and code, that predicts reversal statistics and dipole strength across a stated parameter box, with calibrated uncertainty, checked on held-out runs it has never seen.

## Why it matters

Geodynamo modellers and paleomagnetists use an emulator to compare core models with the record of past field reversals in rocks. On day one they would scan a parameter range and see which core assumptions can produce the reversal rate in the record, and where the answer is uncertain.

## The benchmark

Status: **needed**.

The reference is a held-out set of full dynamo simulations that were not used in training, generated with the same code family after the emulator is frozen. Each run gives a time series of dipole moment. The harness compares reversal statistics and mean dipole moment with the emulator's predictions, and checks whether the reported uncertainties cover the true values about as often as they should. Speed is measured on a 64-core CPU node.

## What exists today

Early studies have tried simple statistical fits and Gaussian-process models to dynamo output. They capture broad trends in a few cases. Training sets in published work are small, and accuracy is usually reported for a handful of settings, so it is unclear how well these fits hold across a full parameter box. Treat the current state as promising but not yet tested at scale.

## Where to start

Pick a small parameter box and generate a design of runs with a space-filling layout, such as a Latin hypercube, using a reduced-cost dynamo setting. Compute reversal rate and mean dipole moment for each run. Fit a Gaussian process or a small neural network that outputs uncertainty. Check calibration on a held-out subset before adding runs where the error is largest. Report the cost of the training set alongside the emulator.

## What counts

The target is met when the emulator passes the three accuracy and speed lines on the held-out set. Partial credit goes to a calibrated emulator on a narrower parameter box, and to a released training set with the code that generated it.
