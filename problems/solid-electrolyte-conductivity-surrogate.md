---
id: solid-electrolyte-conductivity-surrogate
title: Surrogate model that predicts lithium conductivity in solid electrolytes
short: A quick model that estimates how fast lithium ions move through a solid crystal from its atomic structure.
field: energy
tags:
- solid-electrolyte
- surrogate-model
- ionic-conductivity
- crystal-structure
- screening
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Materials teams could rank thousands of candidate crystals for solid-state batteries in an afternoon, and send only a short list to slow simulations.
target:
- metric: Log10 error of predicted room-temperature conductivity against measured values on a blind set of crystals
  goal: ≤ 0.5 log units (MAE)
- metric: Rank correlation (Spearman) of predicted against measured conductivity on the blind set
  goal: ≥ 0.7
- metric: Time to score 10,000 candidate structures, one 16-core CPU node
  goal: ≤ 30 minutes
- metric: Licence and build
  goal: OSI-approved licence, code and weights public
compute: Training uses published structure and conductivity records, and a few GPU-days for the model. Scoring runs on a CPU node. Structure generation for new candidates adds no extra compute cost.
starting_points:
- name: pymatgen
  url: https://github.com/materialsproject/pymatgen
  note: A Python library for reading, writing and analysing crystal structures.
- name: Materials Project
  url: https://materialsproject.org
  note: A large public database of computed crystal structures and properties.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A solid electrolyte is a crystal that conducts lithium ions but not electrons. Solid-state batteries need one that conducts well at room temperature. Many candidate crystals have been described, but measuring conductivity for each one is slow and expensive.

The problem is that conductivity depends on subtle features: the size of the channels ions pass through, how crowded the lithium sites are, and the bonding around them. Simple rules of thumb work for some families of materials and fail for others. Slow molecular simulations capture the physics but cost too much to run on every candidate.

The task is to build a surrogate, a fast learned model, that takes a crystal structure and returns a conductivity estimate. It has to be accurate on compounds it was not trained on and quick enough to screen large lists.

## Why it matters

Battery researchers use conductivity estimates to choose which solid electrolytes to synthesize. A reliable screen cuts the list from thousands of structures to a few dozen before any lab work starts.

## The benchmark

Status: **needed**.

Training data come from published measurements of lithium-ion conductivity in crystalline solids, paired with the crystal structures they were measured on. A blind set of crystal families is held out by the benchmark keepers, and its measurements stay private until scoring. Predictions are compared on a log scale. The harness also times scoring on a fixed 16-core CPU node and checks that no test compound appears in the training data by composition and structure.

## What exists today

Machine-learned models for materials properties exist, but few are trained on ionic conductivity specifically. Descriptor-based models work within a single family of compounds and drop off on new chemistry. Errors of several orders of magnitude are common when a model is applied outside its training family, so rankings are only trusted within a closely related set of structures.

## Where to start

Collect published conductivity measurements with their structures, and check the data for duplicates. Build descriptors from site geometry, bond valence sums and lithium sublattice connectivity. Compare gradient-boosted trees with graph neural networks. Hold out whole structure families during validation, not random splits. Quantify uncertainty so that the output marks which predictions are unreliable.

## What counts

Meets the target if all four lines pass on the blind set. Partial results earn credit for a model that meets the rank-correlation line on held-out families, or for uncertainty estimates that flag at least 80 percent of the largest errors.
