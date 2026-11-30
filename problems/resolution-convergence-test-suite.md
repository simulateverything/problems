---
id: resolution-convergence-test-suite
title: A convergence test suite for subgrid gas models
short: A standard set of runs that shows whether a gas model still gives the same answers when the resolution changes.
field: cosmology
tags:
- convergence
- resolution
- subgrid
- testing
- simulation
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Groups could show that their results do not depend on resolution before they publish, which would make comparisons between codes fair.
target:
- metric: Stellar mass at fixed halo mass when the gas mass resolution changes by 8 times, vs the highest-resolution run
  goal: ≤ 0.1 dex
- metric: Gas fraction in halos above 10¹³ solar masses when the resolution changes by 8 times, vs the highest-resolution run
  goal: ≤ 5%
- metric: Run time for the full suite of four resolutions, one 64-core CPU node
  goal: ≤ 1 week
compute: A CPU cluster for the highest-resolution runs. The lower-resolution runs are cheap by comparison.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Gas models are tuned at one resolution. When the resolution changes, the same settings often give different stars and gas in halos. A result that depends strongly on resolution is not a result about the universe. It is a result about the code.

Checking this needs a set of runs at several resolutions with the same initial conditions and the same settings. The key numbers are the stellar mass and gas fraction at fixed halo mass. Good tests report the change at each step in resolution, and show whether the trend is flat or still moving.

The ask: a standard suite of runs and analysis scripts that checks the main gas outputs across resolution and reports the change in a common format.

## Why it matters

Simulation teams need to prove that their results are not an artifact of resolution. On day one, a team would run the suite on a new gas model and attach the convergence report to any paper that uses it.

## The benchmark

Status: **needed**.

The reference is the highest-resolution run in the suite, using the same initial conditions and seeds. The suite is tested on a set of boxes with seeds chosen after the suite is frozen. The harness reports the stellar mass and gas fraction changes between resolutions, and the total run time for four resolutions on one 64-core CPU node.

## What exists today

Resolution tests are part of most large simulation projects. Results are often shown for a few halos or a small set of outputs. Formal suites are less common, and their outputs are not always in a common format. Convergence is hard to show for the smallest halos, where the number of resolution elements is small.

## Where to start

Choose a set of resolutions that differ by factors of two, with identical initial conditions. Run the same gas model at each one and measure the stellar mass and gas fraction at fixed halo mass. Plot the change at each step to see whether it converges. Write the analysis as a script that prints a table, and test it on a second model. Then decide how to report halos where the result does not converge.

## What counts

A solution meets the target when the stellar mass, gas fraction and run time lines are all met. Partial credit goes to a suite that meets the stellar mass line for two resolutions, or one that gives a clear convergence report without a fixed threshold.
