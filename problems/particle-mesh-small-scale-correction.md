---
id: particle-mesh-small-scale-correction
title: A particle-mesh solver with a small-scale correction
short: A fast gravity method that uses a grid, plus a correction that restores the pulls between nearby particles where the grid is too coarse.
field: cosmology
tags:
- particle-mesh
- gravity
- n-body
- fft
- correction
difficulty: 41
benchmark: needed
status: open
reviewed: false
unlocks: Large boxes could be run on a few nodes with particle-mesh speed while keeping the small-scale clustering that matters for halos.
target:
- metric: Matter power spectrum error at k between 0.1 and 1 h/Mpc vs a direct tree-code reference on the same initial conditions, measured on one 64-core CPU node
  goal: ≤ 1%
- metric: Two-point correlation error at separations below 1 Mpc/h vs the same reference
  goal: ≤ 3%
- metric: Wall time for a 2048³-particle box, one 64-core CPU node
  goal: ≤ 3 h
compute: A CPU node for the main runs and a tree-code reference on a larger allocation. Development needs many medium boxes.
starting_points:
- name: FastPM
  url: https://github.com/rainwoodman/fastpm
  note: A particle-mesh code in the same family, a useful base for the mesh part.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A particle-mesh code moves particles using a force computed on a grid, with a Fourier transform. This is fast, because the cost grows with the grid rather than with pairs of particles. Its weakness is small scales. Two particles closer than a few grid cells feel a smoothed pull, so clustering inside halos comes out too weak.

The usual fix is a short-range correction, which adds a direct pull between nearby particles on top of the grid force. This restores small-scale clustering, but it adds cost and must be tuned so the two parts join cleanly. Errors near the join are hard to see in summary statistics.

The ask: a particle-mesh solver with a correction that works across a range of scales, with measured errors against a tree-code reference, and a speed advantage on one large CPU node.

## Why it matters

Survey teams need many large boxes to compare against data, and cannot afford a full tree code for each. On day one, a group would generate a set of boxes with this solver for a covariance study.

## The benchmark

Status: **needed**.

The reference is a tree code run on the same initial conditions, which are generated from fixed seeds. The test set uses fresh seeds chosen after the code is frozen. The harness reports the power spectrum error between k of 0.1 and 1 h/Mpc, the two-point correlation error below 1 Mpc/h, and the wall time on one 64-core CPU node.

## What exists today

Particle-mesh codes are widely used for fast simulations, and several have short-range corrections. Their accuracy is good on large scales. Small-scale clustering is usually weaker than in tree codes unless the correction is pushed to high cost. The join between grid and direct forces is tuned by hand in most codes, and its effect on summary statistics is not always reported.

## Where to start

Begin with a plain particle-mesh run and measure the power spectrum against a tree-code reference. Add a short-range correction and measure how the error changes with its range. Check the joint for artifacts by looking at pair statistics at small separations. Tune the range on a training set of seeds, then test on fresh ones. Record the wall time at each setting so the cost of the correction is visible.

## What counts

A solution meets the target when all three lines are met. Partial credit goes to a solver that meets the power spectrum line on a smaller box, or one that meets the correlation line but not the wall time line.
