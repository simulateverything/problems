---
id: learned-reynolds-stress-generalising
title: A learned Reynolds-stress closure that works on unseen shapes
short: A machine-learned turbulence model trained on detailed simulations that still gives sound results on geometries it has never seen.
field: fluids
tags:
- machine-learning
- reynolds-stress
- rans
- turbulence
- generalisation
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Design teams could drop a trained turbulence model into a RANS workflow and expect reasonable results on new shapes, cutting the need for full simulations on every candidate.
target:
- metric: Reynolds stress and mean velocity on held-out flows (geometries and Reynolds numbers absent from training), against DNS or high-fidelity LES
  goal: ≤ 10% RMS error across the held-out flows
- metric: Fraction of held-out steady runs that converge without a solver crash in the target RANS code
  goal: ≥ 95%
- metric: Wall time per steady run of 10^6 cells including model inference, one 16-core CPU node
  goal: ≤ 1.5× the baseline RANS run
compute: Training data generation is the main cost, as DNS or LES runs are expensive. Training itself and the coupled RANS runs fit on one GPU and one 16-core CPU node.
starting_points:
- name: OpenFOAM
  url: https://www.openfoam.com
  note: An open RANS code where a trained closure can be coupled and tested on new geometries.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Learned turbulence models try to capture what detailed simulations know about turbulence, and then use that knowledge in fast RANS runs. Several research groups have trained neural or tensor-based closures on DNS data and shown gains on flows similar to the training set. That is an encouraging start, but the hard part is generalisation.

RANS runs are sensitive to small errors in the stress model. A closure that fits the training flows can still misjudge a new geometry, and inside a coupled solver it can make the iteration diverge. So a model that looks good on paper may not produce a usable run.

The task is to build a learned Reynolds-stress closure that is accurate on flows it was not trained on, and that converges reliably inside a standard RANS solver. Passing a fixed test set is not enough; it must work on new shapes and new Reynolds numbers.

## Why it matters

Aerospace and automotive teams would use it to screen designs at RANS cost while getting better stress predictions. On day one, a model that generalises lets them evaluate new shapes without generating fresh DNS data each time.

## The benchmark

Status: **needed**.

Reference data come from DNS and high-fidelity LES of a family of flows, split into training and test sets. Several geometries and Reynolds numbers are held out, and the benchmark keepers generate their reference data after the model is frozen. The harness reports stress and velocity error on the held-out flows and the convergence rate of coupled runs. Speed is measured on one 16-core CPU node.

## What exists today

Trained neural and tensor-basis closures have shown gains on the families they were trained on. Their accuracy often drops on flows far from training, and they are not always stable inside a coupled solver. A shared, blind benchmark that tests new geometries is still uncommon, so claims of generalisation are hard to compare.

## Where to start

Generate a training set from DNS or LES of simple geometries, and train a tensor-basis closure with its invariance built in. Couple it to OpenFOAM and check convergence on the training flows first. Then test on geometries and Reynolds numbers left out of training, and report the convergence rate on those cases alongside the accuracy.

## What counts

Meeting the held-out error and convergence targets counts as full success. Partial credit goes to a closure that converges on all held-out cases at a lower error than the baseline, or one that improves accuracy on a single held-out geometry.
