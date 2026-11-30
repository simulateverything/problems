---
id: binary-grid-emulator-detailed-models
title: Emulator for detailed binary evolution grids
short: A fast model that predicts the outcome of a detailed binary stellar evolution run from its starting masses, orbit and metallicity.
field: astrophysics
tags:
- binary evolution
- emulator
- stellar grids
- population synthesis
- interpolation
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Population studies could use detailed binary physics for every system in a population, instead of simplified rules, with the emulator's errors stated.
target:
- metric: Error in final masses and separation versus detailed binary runs on a held-out set of starting conditions, mean log10 error
  goal: ≤ 0.1 dex
- metric: Fraction of held-out runs with error above 0.3 dex in any output quantity
  goal: ≤ 5 %
- metric: Evaluation time per binary, one CPU core
  goal: ≤ 0.1 ms
compute: Generating the training grid needs many thousands of detailed binary runs, which is a CPU-cluster job of several weeks. Training the emulator takes a few GPU-hours.
starting_points:
- name: MESA
  url: https://docs.mesastar.org
  note: A public stellar evolution code that can generate detailed binary runs for the training grid.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Detailed models of binary stars follow each star's structure as the pair exchanges mass and angular momentum. They capture effects that simple rules miss, such as the response of a donor star to losing mass. These models are the most accurate description of binary evolution, but a single run takes minutes to hours.

Population studies need outcomes for millions of binaries, so they use simplified rules. The rules can differ from the detailed models in ways that change the predicted merger rates, and the size of the change is hard to judge.

The problem asks for an emulator trained on detailed binary runs. It must predict final masses, orbit and spins for any starting conditions in the grid, and must be tested on held-back starting conditions to show its errors.

## Why it matters

Population modellers use an emulator to bring detailed binary physics into large studies. Gravitational-wave and X-ray binary teams use the predicted outcomes to compare with observed systems.

## The benchmark

Status: **needed**.

Reference outcomes come from detailed binary runs with a public stellar code at starting conditions chosen by the benchmark keepers after the emulator is frozen. These conditions are never used for training. The harness reports the log error in each output and the fraction of runs with large errors on that set, and times evaluation on the stated CPU core.

## What exists today

Detailed binary grids exist for a few sets of starting conditions and have been published by several groups. Simplified rules are used in most population codes. Interpolation within published grids is common, but emulators trained on large grids and tested on blind starting conditions are rare, and they are not yet standard in population work.

## Where to start

Choose a set of starting masses, separations and metallicities that covers the population of interest. Run detailed binary models over the grid, recording the final state. Train an emulator on a reduced representation of the outcome. Test on held-back starting conditions and add runs where errors are largest. Publish the emulator and its training grid.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to an emulator that meets the error line for one stellar mass range, and to a documented set of outcomes where the emulator is least accurate.
