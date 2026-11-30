---
id: rate-capability-surrogate-from-microstructure
title: Fast rate-capability surrogate for electrode microstructures
short: A fast trained model that estimates how well an electrode keeps its capacity at high charge rates, from simple descriptors of its structure.
field: energy
tags:
- surrogate model
- rate capability
- battery electrodes
- microstructure
- machine learning
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Electrode designers could score thousands of candidate microstructures in seconds, using a model that stands in for slow transport simulations.
target:
- metric: Capacity retention at 3C, compared with a resolved transport simulation on 200 held-out microstructures; mean absolute error
  goal: ≤ 2 percentage points
- metric: Error on microstructures with particle sizes outside the training range, compared with the resolved simulation; mean absolute error
  goal: ≤ 5 percentage points
- metric: Prediction time per microstructure, one laptop CPU
  goal: ≤ 0.1 s
compute: A few CPU-weeks to generate training labels and fit the model. Labels are made with resolved transport runs of a few GPU-hours each.
starting_points:
- name: PyBaMM
  url: https://github.com/pybamm-team/PyBaMM
  note: Open battery modeling framework useful for generating continuum reference labels.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Simulating how an electrode performs at high charge rates means solving transport in its full three-dimensional pore structure. That is accurate but slow. A designer who wants to compare hundreds of coating options needs a much faster estimate, and a trained model can provide one if it has seen enough correct examples.

The problem is to build a surrogate model that takes a few descriptors of an electrode's microstructure, such as porosity, particle size spread and tortuosity, and predicts its capacity retention at a high charge rate. The surrogate must be trained on resolved transport results, and it must be checked on structures outside its training range.

A working tool would let a designer filter a large set of candidate microstructures before running the slow solver on the survivors.

## Why it matters

Battery developers compare electrode options before committing to a costly test cycle. On day one, a developer would score a list of candidate coatings with the surrogate, keep the top few, and confirm them with a resolved simulation.

## The benchmark

Status: **needed**.

Reference numbers come from resolved transport simulations on synthetic microstructures produced by a fixed open packing code. Two hundred microstructures are held out and never used for training, and a further set uses particle sizes outside the training range. The harness reports error on both sets and measures prediction time on one laptop CPU.

## What exists today

Machine-learning surrogates for battery performance exist, mostly trained on cell-level cycling data rather than on microstructure. Surrogates trained on resolved simulations are less common and usually tested only inside the training range. Their accuracy outside that range is often the weak point, and it is not yet clear which descriptors carry the most information.

## Where to start

Start with a small set of descriptors and a simple regression model, such as a gradient-boosted tree or a small neural network, trained on a few hundred resolved runs. Add descriptors one at a time and keep only those that improve held-out error. Test extrapolation by holding out the largest and smallest particle sizes. Report the descriptors that matter, since that is useful to designers even if the model is later replaced.

## What counts

A submission meets the target if all three lines are met on the held-out set. Partial credit goes to a surrogate that meets the in-range line only, and to a published dataset of labels with a documented generator that others can extend.
