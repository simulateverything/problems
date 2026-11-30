---
id: two-state-switch-protein-design
title: Designed proteins that switch between two shapes on demand
short: A method for designing one amino acid sequence that can fold into two different shapes, so that a small signal flips it from one to the other.
field: biology
tags:
- protein design
- conformational switch
- multi-state design
- molecular dynamics
- allostery
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: Sensors and switches built from single proteins that change shape when a target molecule binds, without a separate reporter.
target:
- metric: Predicted probability of each of two target states for the designed sequence, both states checked with a fixed predictor, 100 held-out pairs of shapes
  goal: ≥ 0.8 for both states in at least 30% of designs
- metric: Free energy difference between the two states from enhanced-sampling molecular dynamics, compared with a reference free energy method on 20 held-out designs
  goal: error ≤ 1.0 kcal/mol
- metric: Wall time for one design and its check, one H100 GPU
  goal: ≤ 24 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A design campaign needs thousands of GPU-hours, mostly for enhanced sampling on each candidate.
starting_points:
- name: ProteinMPNN
  url: https://github.com/dauparas/ProteinMPNN
  note: Sequence design for a fixed backbone, a base for multi-state sequence search.
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: GPU molecular dynamics for checking both states.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most designed proteins have one shape. Some natural proteins switch between two, and this is how they act as sensors and motors. Designing a sequence that is happy in both shapes, and tilts toward one or the other on a small signal, is a much harder target than designing a single stable fold.

The difficulty is that the two states compete. A sequence that favours one state often hides the other, and the energy gap is small enough that small errors in a model change the answer. Checking the switch also needs sampling of the path between the shapes, which is expensive.

The task is to build an open method that designs a sequence for two given shapes and checks both states, including a rough estimate of their free energy difference. It should report designs that hold both states, not only ones that favour one.

## Why it matters

Synthetic biologists building biosensors and molecular switches, and structural biologists who want to test ideas about allosteric change. They use it on day one to shortlist sequences that could be tested for a two-state response in the lab.

## The benchmark

Status: **needed**.

Use a set of natural two-state proteins with experimental structures for both states, and hold out pairs of shapes from the design method's training. Score each designed sequence with a fixed structure predictor for each state, and estimate the free energy difference with enhanced sampling. Compare the free energy estimates with a reference free energy method on a held-out subset of 20 designs, and time one design on one H100.

## What exists today

Multi-state design has been tried on small proteins, and some designs with two shapes have been reported. Many tools optimise for one state and then check the other by hand. The free energy estimates for the switch are often rough, and reference-grade values are expensive, so the accuracy of current pipelines on new pairs of shapes is not well known.

## Where to start

Begin with a fixed backbone pair and search sequences that score well in both states, using a sequence design tool with a joint objective. Keep the search and the check separate, so the check is not fitted to the design. Use enhanced sampling on a few designs to calibrate a cheaper estimator, then check the estimator against the reference on a held-out set. Accept that the success rate may be low, and report it as it is.

## What counts

Meeting all targets earns full credit. Partial credit goes to a method that meets the two-state probability target on fewer designs, or that meets the free energy target on a subset of pairs.
