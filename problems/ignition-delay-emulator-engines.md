---
id: ignition-delay-emulator-engines
title: Fast ignition-delay emulator for engine simulations
short: Predicts how long a fuel-air mixture takes to ignite under the pressures and temperatures inside an engine, at a cost that suits three-dimensional engine models.
field: chemistry
tags:
- ignition-delay
- emulator
- engines
- surrogate
- combustion
difficulty: 24
benchmark: needed
status: open
reviewed: false
unlocks: Engine designers could include realistic ignition chemistry in full three-dimensional engine simulations, instead of a simple ignition timing model.
target:
- metric: Mean absolute error in log10 of ignition delay vs measured values, held-out fuels and conditions
  goal: ≤ 0.15 log units
- metric: Time to evaluate ignition delay for 10⁶ cells in one engine time step, one H100 GPU
  goal: ≤ 1 second
- metric: 'Pass/fail: the emulator covers pressures and temperatures spanning an engine cycle for the fuels tested'
  goal: 'Yes'
compute: Training needs a table of ignition delays from a detailed mechanism over a grid of conditions, which is a few days on a CPU cluster. Evaluation runs on a GPU during an engine simulation.
starting_points:
- name: Cantera
  url: https://github.com/Cantera/cantera
  note: Open-source kinetics toolkit that generates the ignition-delay table used for training.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In an engine, the fuel-air mixture ignites at a time set by its chemistry and by the local pressure and temperature. A three-dimensional engine model has millions of cells, and each one needs an ignition estimate at every time step.

Full chemistry is too slow for that. Simple timing models are fast, but they do not capture how the fuel changes the ignition, and they fail for fuels they were not fitted to.

The task is to build an emulator of ignition delay that is fast on a GPU, accurate across an engine cycle, and tested on fuels held out from training.

## Why it matters

Engine developers would use it on day one in three-dimensional engine simulations to test how a new fuel or a combustion strategy changes knock and ignition timing.

## The benchmark

Status: **needed**.

Reference data are measured ignition delays from published shock-tube and rapid-compression experiments, and ignition delays from a detailed mechanism for conditions not measured. The benchmark keepers hold out fuels and conditions not used in training. The harness reports the log error on held-out conditions and the evaluation time on one H100 GPU.

## What exists today

Simple ignition timing models and fitted correlations are standard in engine codes, and they are fast. Detailed chemistry in three-dimensional engine models is possible for small mechanisms, but it is slow. Learned emulators exist in research work, and few are open and tested on held-out fuels.

## Where to start

Begin with one fuel and a grid of temperatures and pressures from an existing mechanism. Train an emulator on the log of the ignition delay. Test on conditions and a second fuel held out from training. Check the emulator at the edges of the engine cycle, where errors are largest. Report the error on each fuel separately.

## What counts

Meets the target if the error, speed and coverage lines all hold on held-out fuels and conditions. Partial credit goes to an emulator that meets the error line for one fuel, with the fuel named.
