---
id: gpu-markov-state-model-builder
title: A GPU builder for Markov state models that matches the reference
short: A fast graphics-card version of the standard tool that groups simulation snapshots into states and counts the jumps between them.
field: biology
tags:
- markov state model
- clustering
- gpu
- kinetics
- trajectory analysis
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Models of a protein's states could be built and rebuilt as new trajectories arrive, instead of once at the end of a project.
target:
- metric: Slowest implied timescales vs the reference builder, same featurisation and lag time, 50 held-out trajectory sets
  goal: relative difference ≤ 2%
- metric: Cluster assignment agreement with the reference, same inputs
  goal: ≥ 95% of frames
- metric: Wall time to build a model from 10⁷ frames with 200 features, one H100 GPU
  goal: ≤ 60 s
- metric: Licence
  goal: OSI-approved, builds from source
compute: Engineering work for a few weeks. Testing needs one GPU and stored trajectory features.
starting_points:
- name: PyEMMA
  url: https://github.com/markovmodel/PyEMMA
  note: A reference Markov model package, used to check the port.
- name: MSMBuilder
  url: https://github.com/msmbuilder/msmbuilder
  note: A second reference implementation with a similar workflow.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A Markov state model turns many short simulations into a map of states and the rates of jumping between them. It is the standard way to read kinetics from simulations, and it relies on clustering the snapshots and counting transitions at a chosen lag time.

The methods are well known, so the challenge is engineering. The clustering and the counting must match the reference, including how ties and edge cases are handled. Large datasets make the standard tools slow, and a slow model is rebuilt less often.

The task is to write a GPU builder for Markov state models that reproduces the reference timescales and state assignments on held-out data, and that is much faster for large datasets.

## Why it matters

Groups that analyse many simulation trajectories, such as folding studies and drug binding kinetics. They use it on day one to build and refine a state model while simulations are still running.

## The benchmark

Status: **needed**.

Use stored feature trajectories from published simulation sets, and hold out a set not used in development. Build a model with the reference and with the GPU builder on the same inputs, and compare implied timescales and state assignments. Time a 10⁷-frame model with 200 features on one H100, and report the median of three runs.

## What exists today

Open Markov model packages are mature and widely used, and they run on CPUs. Their clustering step is the slow part for very large datasets. GPU versions of clustering exist in research code, but a documented builder that reproduces a reference model closely is less common.

## Where to start

Start with the clustering step, since it dominates the cost, and check its assignments against the reference on a small dataset. Port the transition counting next, then the eigen-decomposition for the timescales. Compare each stage on held-out data, and keep the lag time and featurisation fixed. Package the builder behind the same interface as the reference.

## What counts

Meeting all targets earns full credit. Partial credit goes to a builder that meets the timescale target on held-out data, even if the timing target is missed.
