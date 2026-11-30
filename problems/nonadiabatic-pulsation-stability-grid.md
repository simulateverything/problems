---
id: nonadiabatic-pulsation-stability-grid
title: Fast pulsation stability map across the Hertzsprung–Russell diagram
short: A quick way to tell which stars pulsate, and which do not, from their basic properties.
field: astrophysics
tags:
- pulsation
- stability-analysis
- instability-strip
- stellar-population
- nonadiabatic
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Population synthesis and survey planning could predict which stars will pulsate without running a full oscillation calculation for each one.
target:
- metric: Instability strip boundary temperature vs a full nonadiabatic reference calculation, main-sequence and horizontal-branch stars
  goal: within 50 K
- metric: Classification accuracy on held-out stellar models, pulsating or stable
  goal: ≥ 95%
- metric: Time to classify 10⁶ stellar models, one 64-core CPU node
  goal: ≤ 10 min
compute: Reference calculations take a CPU cluster for days. The fast classifier runs on a laptop or one CPU node.
starting_points:
- name: GYRE
  url: https://gyre.readthedocs.io
  note: An open nonadiabatic oscillation code used as the reference for stability.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some stars pulsate and others do not, and the difference depends on how gas absorbs and releases heat as it moves up and down in the star. A pulsation mode is unstable when the driving exceeds the damping over one cycle. Deciding this needs a nonadiabatic calculation of the mode, which accounts for heat exchange. Surveys and population studies want to know which of millions of stars will pulse, and running the full calculation for each one is too slow. The task is to build a classifier and a boundary map that reproduce the full calculation across the Hertzsprung–Russell diagram, and that say when they are unsure. Accuracy matters more than speed. A fast map that puts the wrong stars on the wrong side of the boundary is useless.

## Why it matters

Asteroseismology surveys, stellar population synthesis and planning of photometric campaigns all need to know which stars are pulsating variables. A fast map lets them choose targets and predict the numbers of variables in a region of sky.

## The benchmark

Status: **needed**.

The reference is a full nonadiabatic calculation of the lowest modes for a grid of stellar models with known parameters. The test set is a separate grid, generated after the classifier is frozen, covering masses and compositions not used in training. The harness reports the boundary temperature error against the reference, the classification accuracy, and the time to classify a million models on one CPU node.

## What exists today

Linear nonadiabatic calculations of pulsation are standard and accurate, and they define the instability strips. Fitting analytic approximations to these strips is common but fails for stars outside the calibrated range. Machine learning classifiers have been trained on specific grids, and their reliability far from those grids is not well documented.

## Where to start

Begin with the radial fundamental mode of a single class of stars, such as Cepheid-like models. Compute the reference stability for a grid of models and fit a boundary with a physically motivated shape. Extend to more modes and classes, and report the uncertainty in the boundary alongside each classification.

## What counts

Meeting the target means placing the instability strip boundary within 50 K of the full calculation, with 95% classification accuracy on held-out models, classifying a million models in ten minutes on one CPU node. Partial credit goes to a correct boundary for radial modes alone, or one that works for main-sequence stars only.
