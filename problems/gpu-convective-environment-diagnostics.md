---
id: gpu-convective-environment-diagnostics
title: Fast storm-environment diagnostics on the full model grid
short: A vectorized calculator for the instability and wind shear that feed severe storms, run on the whole model grid at once.
field: climate
tags:
- cape
- wind shear
- severe storms
- gpu
- diagnostics
difficulty: 15
benchmark: needed
status: open
reviewed: false
unlocks: Every hourly output field of a long run could carry storm-risk indices, not only a few sampled days.
target:
- metric: CAPE and CIN vs MetPy on the same profiles, relative error, 99% of held-out profiles
  goal: ≤ 1%
- metric: Wall time for one hourly year at 25 km, one H100 GPU
  goal: ≤ 1 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few GPU-hours for development. The checks run on a laptop CPU.
starting_points:
- name: MetPy
  url: https://github.com/Unidata/MetPy
  note: A well-tested Python library for these calculations, and the reference for accuracy.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Severe thunderstorms need two things. The air must be unstable, so that a parcel lifted from near the ground keeps rising. The wind must also change with height, so that storms organise and last. The standard measures are CAPE, which counts the energy available to a rising parcel, and the wind shear over the lowest few kilometres.

CAPE is computed one column at a time, using a choice of parcel and a rule for where the profile ends. Those choices change the answer, and a model can differ from a library in small but important ways. Computing these for every column, every hour, for a long run is a lot of work on a CPU.

This problem asks for a vectorized calculator that matches the standard library on a wide range of profiles and runs on the whole grid at once on a GPU.

## Why it matters

Forecasters and climate scientists use CAPE and shear to find where severe storms are likely. A fast whole-grid version lets a model output storm-risk fields at every hour, so that studies of severe storm climate do not rely on a few sampled days.

## The benchmark

Status: **needed**.

The reference is MetPy's CAPE and CIN calculation, with the same parcel choice, run on the same profiles. The test set is a few million atmospheric profiles from a public reanalysis, held out by the benchmark keepers, and includes very dry, very moist, and shallow profiles.

The harness reports the relative error for each profile, the share of profiles within 1%, and wall time for one hourly year at 25 km on one H100 GPU and on one 64-core CPU node.

## What exists today

MetPy and similar libraries compute CAPE, CIN and shear one profile at a time, using standard parcel methods. They are accurate and well tested, but they are not built for whole-grid GPU runs. Model codes carry their own versions, which may differ in parcel choice and in how they treat the top of the profile. Those differences matter most for the extreme cases people care about.

## Where to start

Write a reference in Python that matches MetPy on a set of profiles. Vectorize the parcel ascent across all columns at once. Handle missing levels and below-ground data, and test the edge cases, such as very dry and very moist profiles. Port to GPU and check accuracy again. Report the cases where the parcel choice changes the answer.

## What counts

Meeting all three targets is a full solution. A calculator that is accurate on most profiles but misses the 1% share earns partial credit for the speed and licence targets.
