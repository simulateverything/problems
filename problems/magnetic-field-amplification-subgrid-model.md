---
id: magnetic-field-amplification-subgrid-model
title: Subgrid model for magnetic field amplification at shocks
short: A rule for how strongly a shock wave boosts the magnetic field, which sets how energetic the particles it accelerates can become.
field: astrophysics
tags:
- magnetic-amplification
- streaming-instability
- shocks
- cosmic-rays
- subgrid-model
difficulty: 65
benchmark: needed
status: open
reviewed: false
unlocks: Shock acceleration models could predict the maximum particle energy from the shock's properties, instead of using a fixed field value.
target:
- metric: Amplified field strength vs a kinetic plasma simulation of the same shock, ratio
  goal: within a factor of 2
- metric: Maximum particle energy vs the same simulation, relative error
  goal: ≤ 30%
- metric: Overhead of the subgrid model in a remnant simulation, one H100 GPU
  goal: ≤ 5%
compute: Kinetic reference runs take a GPU for days each. Calibration needs about twenty such runs, a GPU node for a few weeks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Cosmic rays streaming ahead of a shock excite waves in the plasma, and these waves grow and amplify the magnetic field. The amplified field lets particles reach higher energies, so the maximum energy of accelerated particles depends on how strongly the field grows. The growth depends on the cosmic-ray current, the shock speed and the gas density, and on the wave damping. Current models use a fixed boost factor or a simple scaling, which can be wrong by large factors. The task is to write a subgrid rule that follows from the local cosmic-ray current and the plasma properties, and that matches kinetic simulations of the amplified field and the maximum energy across the shock strengths that matter for remnants.

## Why it matters

The maximum energy of cosmic rays from a remnant is one of the main outputs of cosmic-ray models. A rule with a physical basis lets those models predict the knee of the spectrum from the remnant's properties.

## The benchmark

Status: **needed**.

The reference is kinetic plasma simulations of shocks with cosmic-ray streaming, at several shock strengths and gas densities. Conditions not used in calibration are chosen after the rule is frozen. The harness reports the amplified field ratio and the maximum energy error against the kinetic runs, and the overhead of the rule in a remnant simulation on one H100.

## What exists today

Simple scaling laws and fixed boost factors are used in most remnant models. Kinetic simulations give the amplification for a limited set of shocks, and their saturation depends on the damping assumed. Subgrid rules have been tested on a few cases only.

## Where to start

Begin with a single strong shock and the kinetic amplified field at one time. Derive the growth rate from the local cosmic-ray current and fit the saturation level. Check the rule against a second shock at different density. Only then test the maximum energy.

## What counts

Meeting the target means matching the kinetic field ratio within a factor of 2 and the maximum energy within 30%, with overhead below 5 percent in a remnant run. Partial credit goes to a rule that meets the field target for strong shocks only.
