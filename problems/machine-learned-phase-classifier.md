---
id: machine-learned-phase-classifier
title: A machine-learned classifier for phases from finite-size data
short: A trained classifier that reads snapshots of a quantum system and labels its phase, so phase boundaries can be located without an order parameter.
field: quantum-matter
tags:
- machine learning
- phase classification
- quantum phases
- finite size
- critical point
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Phase diagrams of new models could be sketched quickly from simulation snapshots, then checked with careful methods.
target:
- metric: Phase label accuracy on held-out snapshots of the 1D transverse-field Ising chain vs exact labels
  goal: ≥ 97 %
- metric: Critical coupling recovered from the classifier's output vs the exact value, relative error
  goal: ≤ 1 %
- metric: Inference time for 10,000 snapshots of 100 sites, one H100 GPU
  goal: ≤ 1 min
compute: Training on labelled snapshots from exact or converged runs, then fast inference. One GPU is enough for training on a single model family.
starting_points:
- name: NetKet
  url: https://www.netket.org
  note: Open tools for sampling and neural quantum states, a source of training snapshots for small systems.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many phases of matter are hard to label from a single number. A neural network can learn to tell the phases apart from snapshots of the system, such as sampled configurations, if it is trained on examples whose labels are known. Once trained, it can scan a parameter and give a boundary.

The danger is that a classifier learns the training data and not the physics. It can place a boundary at the wrong position, or it can be fooled by finite-size effects. Its output must be checked against exact labels and against a method that does not use learning.

The task is a classifier that is trained on labelled snapshots, tested on held-out snapshots and held-out parameters, and produces a critical coupling that agrees with an exact reference. It should report where it is unreliable.

## Why it matters

Those who map phase diagrams for new models, and who want a fast first pass before careful work, use classifiers to sketch the boundaries. A tested classifier gives a starting point they can trust.

## The benchmark

Status: **needed**.

Reference data come from exact labels for the one-dimensional transverse-field Ising chain, where the critical coupling is known. The benchmark uses coupling values and system sizes fixed after the classifier is frozen, and a second set of snapshots held back for the final check. The harness reports the label accuracy on held-out data, the critical coupling error, and the inference time on one reference GPU.

## What exists today

Machine-learned phase classifiers have been tested on several classical and quantum models, and they often locate boundaries roughly right. Their accuracy near the boundary, and their behaviour for models with no exact reference, are less well established. Benchmarked tools with held-out parameter tests are scarce.

## Where to start

- Train on exact labelled snapshots of a small Ising chain, and test on held-out couplings.
- Check the boundary position against the exact critical coupling.
- Increase the chain length, and test whether the classifier generalises to new sizes.
- Report the region near the boundary where the labels are unreliable.

## What counts

Meeting the accuracy and critical coupling targets on held-out data earns full credit. A classifier that gives correct labels on small chains, with honest unreliability reports, earns partial credit.
