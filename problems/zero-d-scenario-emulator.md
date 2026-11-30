---
id: zero-d-scenario-emulator
title: Emulator for 0D tokamak scenario models with calibrated uncertainty
short: A fast trained stand-in for a simple zero-dimensional model of a tokamak discharge, with honest uncertainty on each prediction.
field: plasma
tags:
- 0d model
- scenario
- emulator
- uncertainty
- tokamak
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Scenario searches could cover thousands of discharge plans, with each one flagged if its prediction is uncertain.
target:
- metric: Fusion power and stored energy vs the reference 0D model, held-out discharge plans
  goal: Within 5%
- metric: Fraction of held-out predictions where the stated interval covers the reference value
  goal: ≥ 95%
- metric: Evaluation time per discharge plan, one laptop CPU
  goal: ≤ 1 ms
compute: Generating the training set runs the reference 0D model many times, which is light on a laptop. Training is quick on a CPU.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A zero-dimensional model treats a tokamak discharge as a few numbers that change in time, such as density, temperature and stored energy. It is simple and quick, and planners use it to test many discharge plans before running a more detailed code.

Even this simple model takes time to run when a scenario search needs many thousands of cases. A trained stand-in can be far faster. The danger is that the stand-in may look precise while being wrong in some corner of the plan space.

This problem asks for an emulator of a zero-dimensional scenario model that matches the reference on held-out discharge plans, gives an uncertainty interval on each prediction, and covers the stated interval on most of them.

## Why it matters

Scenario planners search thousands of discharge plans to find fusion-power targets that fit the machine limits. On day one, a team would run the emulator over a grid of plans and send only the ones with a wide interval for a detailed check.

## The benchmark

Status: **needed**.

Reference data are outputs from the reference zero-dimensional model on a public set of discharge plans. A held-out set of plans is generated with a fixed seed after the emulator is frozen, and each one is checked against the reference model. The test covers plans near the limits of the machine.

The harness reports power and energy error, interval coverage and evaluation time on one laptop CPU.

## What exists today

Zero-dimensional scenario models are widely used, and surrogates for them are common in planning studies. Few are published with calibrated intervals that are checked on held-out plans. Honest status: the reference models are quick, and simple surrogates exist, but calibrated uncertainty on the surrogate is rarely reported.

## Where to start

Generate a Latin hypercube of discharge plans and run the reference model on each. Fit a small neural network or Gaussian process to the outputs, and add a split-conformal interval. Test on held-out plans, including ones near the machine limits. Report the coverage and the width of the intervals across the plan space.

## What counts

An emulator that meets the accuracy and coverage targets on held-out plans, and evaluates in a millisecond on a laptop CPU, meets the goal. Partial credit goes to an emulator that meets the accuracy target but not the coverage target.
