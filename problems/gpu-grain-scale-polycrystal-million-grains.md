---
id: gpu-grain-scale-polycrystal-million-grains
title: Full-field crystal plasticity for polycrystals of a million grains
short: A solver that can run a three-dimensional metal sample containing a million grains, with the grain-level physics kept intact.
field: mechanics
tags:
- crystal plasticity
- large-scale
- polycrystal
- gpu
- parallel computing
difficulty: 78
benchmark: needed
status: open
reviewed: false
unlocks: Sample-scale predictions, such as the strength of a full forged component, would rest on grain-level physics rather than on averaged models.
target:
- metric: Stress-strain curve for a 10⁶-grain polycrystal against a reference solver on 5 held-out grain sets, relative error
  goal: ≤ 3 %
- metric: Wall time for a 10⁶-grain polycrystal to 3 % strain, one 64-node CPU cluster
  goal: ≤ 72 h
- metric: Strong scaling efficiency from 16 to 256 nodes on a 10⁸-voxel model
  goal: ≥ 50 %
compute: Development needs a CPU cluster of several hundred nodes, and reference runs of large volumes take weeks. A single large run needs a few thousand core-days.
starting_points:
- name: DAMASK
  url: https://damask.mpie.de
  note: A parallel spectral solver whose design is the baseline for scaling studies.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A metal part contains millions of grains, each slightly different in orientation. Simulating every grain at full detail is the only way to know which grains carry the largest stresses, and that shapes how a part fails. Current full-field solvers can handle a few hundred thousand grains, which is still small for a real forged part.

The obstacles are the memory needed for the grain data, the communication between parts of the model as they run in parallel, and the cost of the iterative solver for the stress field. Each of these grows faster than linearly with the number of grains, so simply adding computers does not solve the problem.

The task is a parallel crystal plasticity solver that runs a model of a million grains on a cluster. It must agree with a reference solver on held-out grain sets, and it must scale across a few hundred nodes.

## Why it matters

Forging and casting engineers need to find stress hot spots in large parts. Grain-level results at this scale would let them check a part's design against the real microstructure.

## The benchmark

Status: **needed**.

Reference results come from a verified solver on smaller grain sets that the new code can also run, with the same constitutive settings. Five million-grain sets are held out and generated after the code is frozen. The harness compares stress-strain curves, and it measures scaling on a 10⁸-voxel model.

The harness reports the stress-strain error on held-out sets, the wall time for a million-grain run on 64 nodes, and the strong scaling efficiency from 16 to 256 nodes.

## What exists today

Spectral and finite element crystal plasticity codes can run hundreds of thousands of grains on large clusters. Scaling beyond a few hundred nodes is rarely shown in the open, and reference results at a million grains are scarce. Most published studies use coarse grain counts and extrapolate.

## Where to start

Begin with a parallel version of an existing solver and measure where time and memory go as the grain count rises. Build a test with 10⁵ grains and check the stress-strain curve against the reference. Improve the communication and the solver preconditioner, then scale to 10⁶ grains. Test the scaling on a 10⁸-voxel model, and keep the held-out grain sets for the final check.

## What counts

A solver that meets all three targets counts as a full solution. Partial credit is given for a solver that meets the accuracy target on a 10⁵-grain set, or for one that meets the scaling target from 16 to 128 nodes.
