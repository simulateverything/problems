---
id: honest-benchmark-for-generative-crystal-models
title: Blind benchmark harness for generative crystal models
short: A standard test that scores computer models which invent new crystal structures, on stability, novelty and property accuracy, using data the model never saw.
field: materials
tags:
- generative-models
- crystal-structure
- benchmark
- materials-design
- validation
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Groups building generative models could compare their results on one fair scale, and readers could tell real progress from a model that only copies its training set.
target:
- metric: Ranking of ten published generative models on a blind test set, reproduced by the harness against the published scores
  goal: Same ranking on all ten
- metric: Stability check of generated structures against a trusted reference energy method, on a held-out set
  goal: Agreement with the reference on ≥ 95 % of the checked structures
- metric: Wall time to score 1000 generated structures, one 16-core CPU node plus one H100 GPU for the reference relaxations
  goal: ≤ 6 hours
compute: A GPU node for the reference relaxations and a CPU node for the analysis. The main cost is relaxing each generated structure with the reference method.
starting_points:
- name: Matbench Discovery
  url: https://github.com/janosh/matbench-discovery
  note: An open benchmark for machine-learned stability prediction, a good model for the metrics and the held-out set design.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Generative models can now propose crystal structures and compositions, but their results are hard to compare. A model can produce structures that look plausible and are simply copies of its training data, or structures that relax into something else when checked with a better method. Without a common test, these differences are easy to miss, and claims of success can rest on a small or self-chosen set.

A good benchmark needs three things: a test set that the model never saw, a check of stability with a trusted reference method, and a measure of how many suggestions are new. Each step has traps, such as the choice of reference method and the way duplicates are counted.

The ask is a harness that takes a generative model's output, runs the three checks against a held-out set kept by benchmark keepers, and reports the results in a fixed form. It must reproduce published rankings of earlier models.

## Why it matters

Researchers who build generative models and teams who choose among them would use it on day one. They would run their model's output through the harness, and see whether it beats the published models on stability and novelty before they report results.

## The benchmark

Status: **needed**.

Reference data are published results from earlier generative models, and reference energies from a trusted electronic structure method on the generated structures. A held-out test set of structures, with their reference energies, is kept by the benchmark keepers and is not released, so that models cannot be trained on it. The harness reports the stability agreement and the novelty measure on this set, and times the run on one H100 GPU and one 16-core CPU node.

## What exists today

Matbench Discovery gives a benchmark for predicting the stability of known and new structures with machine-learned models, and it has a clear design for held-out sets. Generative models have their own test sets in published papers, but these differ in the stability method and the novelty measure. No single open harness covers generation, stability, novelty and property accuracy under one held-out set.

## Where to start

Reproduce the stability ranking of a few published generative models from their public outputs, and check that the harness agrees. Fix the reference method and its settings in a file, so that results can be reproduced. Add the novelty measure as a comparison with a fixed database, and test it on known duplicates. Keep the held-out set private, and publish only the scoring code and the results summary.

## What counts

Meeting the target needs the ranking reproduction, the stability agreement and the run time together. Partial results are a harness that reproduces the ranking of published models on a public subset, and a novelty measure that catches known duplicates.
