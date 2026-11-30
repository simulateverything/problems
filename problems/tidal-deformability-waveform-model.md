---
id: tidal-deformability-waveform-model
title: Waveform model for neutron stars that stretch in each other's gravity
short: A detector model that includes the way a neutron star is deformed by its partner before the two collide, which carries clues about its inner structure.
field: astrophysics
tags:
- tidal effects
- neutron stars
- waveforms
- gravitational waves
- numerical relativity
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Analyses of neutron-star mergers could measure how easily neutron stars deform, and so constrain the equation of state of dense matter, from the inspiral alone.
target:
- metric: Mismatch between the model and held-out numerical relativity waveforms of binary neutron stars over the inspiral, worst case over the held-out set
  goal: ≤ 1 %
- metric: Bias in the recovered tidal deformability on injected signals, relative to the injected value
  goal: ≤ 10 %
- metric: Time to evaluate one waveform, one 64-core CPU node
  goal: ≤ 20 ms
compute: Calibration needs a set of numerical relativity runs with tidal effects, which are costly, plus CPU time for injection tests.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When two neutron stars orbit each other, the gravity of each one stretches its partner. This tidal effect changes the orbit and the gravitational wave in the last few orbits before merger. The size of the effect depends on how stiff the neutron star material is, so the signal carries information about the equation of state of dense matter.

Waveform models must include this effect accurately, or the inferred stiffness will be biased. Simple tidal models are fast but may not match numerical relativity near merger. Numerical runs with tides are costly and cover only a limited range of stars.

The problem asks for a waveform model that includes tides accurately across the inspiral, calibrated against numerical relativity. It must recover injected tidal deformability without bias on simulated signals.

## Why it matters

Nuclear physicists use the recovered tidal deformability to rule out equations of state for dense matter. Gravitational-wave analysts need the model for every neutron-star merger search and parameter estimate.

## The benchmark

Status: **needed**.

Reference waveforms come from numerical relativity runs of binary neutron stars, some from public catalogues. The benchmark keepers hold back a set of runs, chosen after the model is frozen, for the mismatch test. Injection tests add simulated signals with known deformability to detector noise, and the recovered value is compared with the injected one. The harness reports the mismatch, the bias, and the timing on the stated CPU node.

## What exists today

Several tidal waveform models are in use. They are accurate through most of the inspiral, and their differences become large near merger, where the numerical relativity runs are most needed. The choice of model affects the inferred stiffness, and the differences between models are often comparable to the statistical error of a single event.

## Where to start

Collect the tidal numerical relativity runs from public catalogues and set some aside. Build a model that uses a post-Newtonian description through the inspiral and a fitted correction near merger, calibrated on the training runs. Check the mismatch on the held-out runs. Run injection tests with a range of deformabilities and record the bias. Publish the model with its calibration and test results.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a model that meets the mismatch line for the inspiral alone, and to an injection study that maps the bias over the mass range.
