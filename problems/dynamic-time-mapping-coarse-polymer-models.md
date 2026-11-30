---
id: dynamic-time-mapping-coarse-polymer-models
title: Time mapping that makes coarse polymer simulations run at real speed
short: A method that tells a bead model how fast its time runs compared with real polymer motion, so its results can be read in seconds.
field: soft-matter
tags:
- coarse-graining
- time scale
- polymer dynamics
- relaxation
- mapping
difficulty: 83
benchmark: needed
status: open
reviewed: false
unlocks: Coarse polymer runs would give real relaxation times in seconds, so plastics could be ranked by flow behaviour before making them.
target:
- metric: Chain relaxation time in seconds, against experimental or atomistic reference values for three polymer melts
  goal: ≤ 30 % deviation
- metric: Mean-squared displacement of chain segments over time, against atomistic reference, for times from 10 ps to 10 ns
  goal: ≤ 15 % deviation at each time
- metric: Wall time to get a relaxation time from a coarse run, one H100 GPU
  goal: ≤ 1 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Reference atomistic runs take days to weeks of GPU time per polymer. The mapping itself needs one GPU and a few hours per polymer.
starting_points:
- name: HOOMD-blue
  url: https://github.com/glotzerlab/hoomd-blue
  note: A GPU coarse engine where the bead runs can be timed and compared.
- name: GROMACS
  url: https://www.gromacs.org
  note: Provides the atomistic reference dynamics for the mapping fit.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A coarse model moves its beads in steps that do not match real time. A coarse run can be fast, but its clock is wrong. Relaxation times read from the run are off by a factor that depends on the chain and the temperature. A mapping is needed to set the clock, so that coarse time matches real time.

The hard part is that a single factor does not work. Different chain motions speed up by different amounts, and the mapping can differ between early and late times. Choosing it from one measured value gives a clock that fails for other quantities.

The task is a method that sets the coarse clock from reference data and then predicts relaxation times for new polymers. It must match real timescales across several decades of time, and it must be checked on quantities that were not used to fit it.

## Why it matters

Polymer engineers need to know how long a melt takes to relax, since that sets processing speed. On day one, a calibrated coarse model gives a relaxation time for a candidate polymer in an hour, instead of a week of atomistic runs.

## The benchmark

Status: **needed**.

The reference is atomistic melt dynamics from public force fields, plus experimental relaxation times for a few polymers. The held-out part is a set of polymers and chain lengths not used to set the clock. The harness checks relaxation time and segment mean-squared displacement against these references, and measures wall time on one H100 GPU.

## What exists today

Dynamic mapping has been applied to individual polymers by hand, with a single time factor fitted per model. Such fits can match one quantity well. They often fail on other quantities or on new chemistries. A general method with checks across quantities is not yet standard.

## Where to start

Pick one polymer and its atomistic melt dynamics. Fit a time factor from the segment mean-squared displacement at one time window. Check the same factor against the relaxation time and at other times. If the factor drifts with time, add a temperature or chain-length term. Then test on a second polymer without refitting.

## What counts

A method meets the target if it passes the relaxation, displacement and wall-time lines on held-out polymers. Partial credit goes to a method that passes the displacement line for one polymer family.
