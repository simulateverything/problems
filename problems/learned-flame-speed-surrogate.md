---
id: learned-flame-speed-surrogate
title: A learned surrogate for laminar flame speed across fuels and conditions
short: Predicts how fast a flame front moves through a fuel-air mixture, using a fast learned model that stands in for a detailed flame simulation.
field: chemistry
tags:
- flame-speed
- surrogate
- machine-learning
- combustion
- emulator
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Burner and engine designers could screen many fuel blends for flame speed in seconds, before running the full simulations on a short list.
target:
- metric: Mean absolute percentage error of laminar flame speed vs measured values, held-out fuels and conditions
  goal: ≤ 5%
- metric: Time to predict flame speed over a grid of 100 conditions, one laptop CPU
  goal: ≤ 1 second
- metric: 'Pass/fail: the surrogate reports when a requested condition lies outside its training range'
  goal: 'Yes'
compute: Training needs a set of flame simulations or measured flame speeds across fuels and conditions. Prediction runs on a laptop.
starting_points:
- name: Cantera
  url: https://github.com/Cantera/cantera
  note: Open-source kinetics toolkit that computes the flame simulations used to train the surrogate.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The laminar flame speed is the speed at which a flame front moves into a fresh mixture. It is a basic property of a fuel, and it controls how burners and engines behave. Computing it needs a detailed flame model, which takes minutes to hours per condition.

Design work needs many conditions and many fuels, so the full calculation becomes the bottleneck. A simple fitted curve covers a narrow range, and it fails when the fuel or the pressure changes.

The task is to build a learned surrogate that predicts laminar flame speed across fuels, temperatures and pressures, with error stated on fuels and conditions held out from training.

## Why it matters

Combustion engineers would use it on day one to screen blends and operating points before the detailed simulations. Flame-speed data feed directly into burner and engine design choices.

## The benchmark

Status: **needed**.

Reference data are measured laminar flame speeds from published flame experiments, and flame simulations from a detailed mechanism for conditions that were not measured. The benchmark keepers hold out fuels and conditions not used in training. The harness reports the percentage error on held-out conditions and the timing on a laptop CPU.

## What exists today

Fitted correlations and small surrogates exist for specific fuels and ranges. Detailed flame simulations are accurate but slow. Learned surrogates for flame speed are used in research, but they are rarely tested on fuels held out from training, and few are open.

## Where to start

Begin with a single fuel-air family with dense measured flame speeds. Train a model on temperature, pressure and equivalence ratio, and test it on conditions held out from the grid. Then add a second fuel and test on it held out. Include a check that flags requests outside the training range. Report the error separately for lean and rich mixtures.

## What counts

Meets the target if the error, timing and range-flag lines all hold on held-out conditions and fuels. Partial credit goes to a surrogate that meets the error line for one fuel family, with the family named.
