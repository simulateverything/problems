---
id: periodic-fast-multipole-gravity
title: A periodic fast multipole gravity solver on GPUs
short: A method that sums gravity between many particles in a periodic box, grouping distant particles into multipole expansions that run well on graphics cards.
field: cosmology
tags:
- fast-multipole
- gravity
- periodic-boundary
- gpu
- n-body
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Periodic boxes could be simulated with no grid artifacts at small scales, which would remove a known source of bias in clustering studies.
target:
- metric: Relative force error vs Ewald direct sum on 10⁵ particles in a periodic box, reference on a 64-core CPU node
  goal: ≤ 10⁻⁴
- metric: Time per force evaluation for 10⁸ particles, one H100 GPU
  goal: ≤ 10 s
- metric: Scaling of time with particle count from 10⁷ to 10⁸ particles, one H100 GPU
  goal: ≤ 1.2 times linear
compute: One GPU for the scaling tests. Accuracy checks need a CPU reference run of a few hours.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The fast multipole method (FMM) groups distant particles into a single expansion, so the cost of summing gravity grows close to linearly with particle count. Tree codes are a simpler relative. FMM can reach much higher accuracy, but its expansions are complicated to implement.

Periodic boxes add a problem. Each particle feels its images in neighbouring boxes, and the sum over images converges slowly. FMM methods for periodic boxes exist, but they must be matched to the image sum and to the accuracy needed for clustering studies.

The ask: a periodic FMM gravity solver that runs well on one GPU, reaches very high force accuracy, and scales close to linearly with particle count.

## Why it matters

Cosmology groups need exact periodic forces for tests of new codes and for small-box studies where grid artifacts matter. On day one, a team would run a set of small boxes to measure how grid errors affect clustering.

## The benchmark

Status: **needed**.

Reference forces come from an Ewald direct sum on a 64-core CPU node, for fixed particle sets that are generated after the code is frozen. The harness reports the relative force error, the time per evaluation on one H100 GPU for 10⁸ particles, and the scaling exponent between 10⁷ and 10⁸ particles.

## What exists today

FMM codes exist for isolated and periodic systems, usually on CPUs or in research codes. GPU versions are less common, and many are tuned for molecular systems rather than cosmology. Periodic FMM methods are usually more complex than the mesh methods used in most cosmology codes, so they are rarely used for large boxes. Accuracy is high in the reported tests, but the cost at large particle counts is not widely published.

## Where to start

Begin with an isolated FMM on the GPU, and check forces against direct summation for a few thousand particles. Add the periodic image sum using a known method, and test its accuracy on a periodic reference. Tune the expansion order and the number of levels for the target accuracy. Measure scaling with particle count carefully, since the constant factor matters as much as the exponent.

## What counts

A solution meets the target when the force error, the time for 10⁸ particles, and the scaling line are all met on one H100 GPU. Partial credit goes to a correct periodic solver that meets the force error line on a CPU, or a GPU solver that meets the timing line on a smaller box.
