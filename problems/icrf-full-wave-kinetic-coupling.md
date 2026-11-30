---
id: icrf-full-wave-kinetic-coupling
title: Self-consistent coupling of ICRF full-wave and kinetic heating
short: A joint simulation of radio-frequency heating in which the wave field and the fast particles it heats are updated together, step by step.
field: plasma
tags:
- icrf
- full wave
- kinetic
- heating
- coupling
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Ion heating predictions for a design could include the feedback between the wave and the heated ions, not a fixed deposition profile.
target:
- metric: Absorbed power per species vs a reference self-consistent calculation on a benchmark case, relative difference
  goal: ≤ 10 %
- metric: Ion temperature profile after a benchmark heating time vs the reference, relative difference
  goal: ≤ 10 %
- metric: Wall time for one coupled heating calculation to steady state, one 8-GPU node
  goal: ≤ 24 h
compute: Hundreds to thousands of GPU-hours for development. Each coupled case needs a full-wave solve and a kinetic solve per step.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Ion cyclotron heating puts radio waves into the plasma at a frequency that matches the ion gyration. The waves are absorbed by the ions, which then change the plasma they sit in. As the ions heat up, their absorption changes, and the wave field changes with it. This feedback is the hard part.

The wave field is found by a full-wave solve over the plasma cross-section. The absorption is set by the velocity distribution of the heated ions, which must be followed with a kinetic solver. Solving the two in turn, step by step, is costly, and errors in one can mislead the other.

The problem asks for a coupled code that updates the wave field and the kinetic distribution together, and matches a reference self-consistent calculation on a benchmark heating case.

## Why it matters

Heating groups need the ion temperature response to plan heating power and antenna settings. On day one, a team could predict how much the ion temperature rises for a planned antenna setting, and whether the power is absorbed where expected.

## The benchmark

Status: **needed**.

The reference is a published self-consistent calculation of ICRF heating on a benchmark plasma, with absorbed power per species and the ion temperature profile. A second plasma, with a different frequency and density, is generated after the code is frozen and held out. The harness compares absorbed power and temperature on both cases, and times one coupled run on one 8-GPU node.

## What exists today

Full-wave ICRF codes and kinetic codes exist and are used for heating analysis. Coupling them self-consistently has been done in a few codes, usually with simplified kinetic models or at lower resolution. Checks of the coupled result against measured heating are limited, and the cost of the coupled loop makes scans rare.

## Where to start

Start with a fixed kinetic distribution and a full-wave solve, and reproduce the absorbed power. Then update the distribution and iterate, checking convergence of each step. Use a damped update to keep the iteration stable. Test the held-out case once the code is frozen. Report the number of iterations needed and the convergence history.

## What counts

A code that meets the absorption, temperature and timing targets on the held-out case meets the problem. Partial credit goes to a code that matches absorbed power without the feedback, or one that converges but does not match the temperature profile.
