---
id: reduced-model-blandford-znajek-power
title: Reduced model of jet power for any black hole spin and field shape
short: A compact formula with checked inputs that gives the power a black hole can launch as a jet, for any spin and magnetic field arrangement.
field: astrophysics
tags:
- blandford-znajek
- jets
- black hole spin
- magnetic fields
- reduced model
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Population studies of black holes could estimate jet power from spin and field strength in a single line of code, instead of relying on one published fit.
target:
- metric: Mean log10 error of jet power versus full general-relativistic simulations on a blind set of spins and field shapes
  goal: ≤ 0.3 dex
- metric: Evaluation time for 10⁶ combinations of spin and field, one laptop CPU
  goal: ≤ 1 s
- metric: Agreement with the standard analytic result for a split-monopole field at all spins, maximum relative error
  goal: ≤ 1 %
compute: Building the model needs a set of full simulations at varied spin and field shape, which is a GPU-cluster job of several weeks. Evaluation is trivial.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A spinning black hole with a magnetic field threaded through its horizon can launch a jet. The power of the jet is set by the spin, the strength and shape of the field, and the way the field is held by the surrounding disk. This process was first described analytically, and the standard formula assumes a simple field shape.

Real fields are more complicated. Simulations show that the power changes with the shape of the field, and that the simple formula can be off by large factors for some arrangements. Full simulations are needed to pin down the answer, and they are too slow for population work.

The problem asks for a reduced model that gives the jet power for any spin and field shape, calibrated against full simulations. It must reduce to the analytic result for the simple case, and must be honest about where it is not valid.

## Why it matters

High-energy astrophysicists use jet power to predict the radio brightness of black holes in surveys. Population modellers use it to estimate how many black holes produce jets, which feeds into models of galaxy growth.

## The benchmark

Status: **needed**.

Reference powers come from full general-relativistic simulations run by public codes at settings chosen by the benchmark keepers after the model is frozen. These blind settings are never used for calibration. The harness reports the log error on the blind set and the evaluation time on the stated CPU. The analytic check uses the standard split-monopole result.

## What exists today

The analytic formula for jet power depends on the spin and the field strength at the horizon, and it is widely used. Simulations show that the power depends on field shape as well, and several fits have been published for a few field families. These fits are accurate near their calibration range and are not well tested for arbitrary field shapes.

## Where to start

Run full simulations for a grid of spins and field shapes, and record the jet power and the horizon field. Build a reduced model that reproduces the analytic result for the split-monopole case and adds corrections for other shapes. Calibrate the corrections on a training set and test them on blind settings. Report the regions where the model is not valid. Publish the formula, the code and the simulations used.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a model that meets the analytic line and the accuracy line over part of the spin range, and to a documented region of validity.
