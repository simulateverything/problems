---
id: transcranial-ultrasound-field-simulator
title: Fast model of focused ultrasound through the skull
short: A quick way to predict where focused ultrasound lands in the brain after passing through the skull.
field: medicine
tags:
- ultrasound
- brain
- skull
- focused ultrasound
- acoustics
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Neurosurgery teams could choose transducer position and power for each patient before the session, and check bone safety limits in advance.
target:
- metric: Peak pressure at the focus vs k-Wave reference on fresh skull models, mean relative error
  goal: ≤ 10%
- metric: Focal position error vs k-Wave reference on fresh skull models, mean absolute error
  goal: ≤ 1 mm
- metric: Wall time for one skull simulation on a 0.5 mm grid, one H100 GPU
  goal: ≤ 60 s
compute: Reference k-Wave runs take hours per skull on a GPU node. Surrogate development needs one or two GPUs for several weeks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Focused ultrasound uses sound waves to heat or stimulate a small spot deep in the brain without surgery. The skull bends and weakens the waves, and its thickness and shape differ between people. Planning means knowing where the focus will land and how strong the pressure there will be.

Wave simulations on a skull scan capture these effects. Accurate full-wave runs can take hours for one skull, which is too slow to test several transducer positions in a clinic. Faster ray-based and approximate methods exist, but they may be less accurate in bone.

The problem is to build a fast model that predicts focal position and peak pressure within stated limits of a full-wave reference, on skulls it has not seen.

## Why it matters

Teams planning focused-ultrasound treatments would use the model to choose transducer position and power before each session, and to check pressure near the skull against safety limits.

## The benchmark

Status: **needed**.

Reference data are full-wave simulations in k-Wave on skull models built from CT scans, with tissue acoustic properties taken from published values and transducer geometries fixed for all runs. Benchmark keepers hold out a set of skull models that the code never sees during development, and score them once. The harness compares focal position and peak pressure with the reference on these skulls, and times one skull on the stated GPU.

## What exists today

k-Wave is an established open toolbox for ultrasound wave simulation and is the standard accuracy reference here. It is accurate but slow for planning a single patient's treatment. Faster approaches, such as ray-based or approximate solvers, are used in some tools and may be less accurate in bone. Open GPU-fast surrogates checked on fresh skulls are not yet common.

## Where to start

Simulate one skull in k-Wave on a coarse grid, then refine it to find how much accuracy the grid costs. Build a ray-based or approximate solver as a baseline, and check it on a few skulls for focal position error. Then port the wave solver to the GPU, or train a surrogate on full-wave output for a fixed transducer design. Keep the transducer geometry fixed at first.

## What counts

Meeting the focal position and pressure lines on fresh skulls within the time limit is a full win. Partial credit for a fast method that gets focal position right but not peak pressure, or for accurate results on a coarser grid that finish in under ten minutes.
