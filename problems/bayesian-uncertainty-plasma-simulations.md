---
id: bayesian-uncertainty-plasma-simulations
title: Uncertainty quantification for plasma simulations with Bayesian calibration
short: An open framework that gives simulated plasma results honest error bars, by fitting the uncertain inputs to experiment and carrying the spread forward.
field: plasma
tags:
- uncertainty quantification
- bayesian calibration
- tokamak
- validation
- emulator
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Simulation results could be reported with error bars that mean something, so a difference from experiment can be called real or noise.
target:
- metric: Coverage of the stated credible intervals for held-out measured quantities, published discharges
  goal: ≥ 90%
- metric: Predictive error on held-out discharges after calibration, vs the uncalibrated simulation
  goal: At least 30% lower
- metric: Wall time for a full calibration on one emulator, one H100 GPU
  goal: ≤ 24 hours
compute: Calibration needs hundreds to thousands of simulation runs, which takes a cluster, and then an emulator. The posterior sampling runs on one GPU.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A plasma simulation has many inputs that are not known exactly, such as transport coefficients, boundary conditions and impurity levels. The result depends on all of them. Comparing one run with one measured discharge says little, because a small change in an input can close the gap.

Bayesian calibration fits the uncertain inputs to the data, and returns a range of plausible answers with stated probabilities. Done well, it shows which discrepancies with experiment are real. The methods need many simulations, and an emulator is usually needed to make them affordable.

This problem asks for an open framework that calibrates a plasma simulation to published discharges and reports credible intervals. The intervals must cover held-out measured quantities at the stated rate, and the calibration must improve predictions over the uncalibrated run.

## Why it matters

Plasma simulation teams and validation groups need to say whether a model agrees with experiment. On day one, a team would run the framework on its own transport model and see which inputs the data constrain, and which remain open.

## The benchmark

Status: **needed**.

Reference data are measured profiles and scalars from a public set of discharges with stated measurement errors, and simulations of a public transport model over a design of inputs. A held-out set of discharges is chosen with a fixed rule after the framework is frozen, and the intervals are checked against the measured values. The test includes discharges outside the calibration set.

The harness reports interval coverage, prediction error and wall time on one H100 GPU.

## What exists today

Bayesian calibration with emulators is used in some fusion validation studies, usually for one model and a few discharges. Frameworks that cover many models and devices are limited. Honest status: the statistical methods are mature, but an open, general framework with checked coverage on held-out discharges is not yet standard.

## Where to start

Choose a transport model with a few uncertain inputs and generate a design of runs. Train an emulator, then fit the inputs to a calibration set of discharges with Markov chain Monte Carlo, including the measurement errors. Test the interval coverage on held-out discharges. Report which inputs are constrained by the data and which are not.

## What counts

A framework that meets the coverage and error targets on held-out discharges and completes a calibration in a day on one GPU meets the goal. Partial credit goes to a framework that meets the coverage target on one device.
