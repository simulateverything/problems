---
id: led-light-extraction-surrogate-model
title: A fast surrogate for how much light an LED surface lets out
short: A trained model that predicts how much light leaves an LED chip when its surface is patterned with tiny shapes, in place of a slow wave simulation for each design.
field: photonics
tags:
- led
- light-extraction
- surrogate-model
- machine-learning
- surface-patterning
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: LED makers could screen many surface patterns in seconds and send only the best few to full-wave runs.
target:
- metric: Light extraction efficiency, against full-wave FDTD results on held-out patterns that were not in the training set
  goal: Mean error ≤ 2 percentage points
- metric: Emission pattern overlap with full-wave results for the same held-out patterns
  goal: Overlap ≥ 0.95
- metric: Prediction time for one pattern, one 16-core CPU node
  goal: ≤ 1 s
compute: Generating the training data takes a set of full-wave runs on a multi-core CPU cluster or a GPU node. Training runs on one GPU in hours. Prediction is cheap.
starting_points:
- name: MEEP
  url: https://github.com/NanoComp/meep
  note: An open time-domain code that can generate the full-wave reference data for surface patterns.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An LED makes light inside a crystal, but much of that light is trapped by total internal reflection at the surface. Tiny patterns on the surface can let more of it escape. Finding a good pattern means solving the wave equations for each design, and each solve takes a long run on a computer.

Designers therefore test only a few patterns, and many promising shapes are never tried. A surrogate is a trained model that learns the link between a pattern and its light output. Once trained, it gives an answer in a fraction of a second. The risk is that a model trained on a few shape families can fail on new ones and give confident wrong answers.

The ask is an open surrogate, with its training data and error bars published, that predicts light extraction and emission direction for several pattern types. It should be checked on patterns it has never seen, and its training data should be released so that others can extend it.

## Why it matters

LED chip designers and display makers would use it on day one. They would enter a pattern size, depth and spacing, and get a ranked list of candidates in minutes. They would send the best few to a full-wave run before making a mask.

## The benchmark

Status: **needed**.

Training data come from full-wave simulations of periodic surface patterns, generated with an open time-domain code and spot-checked against a second solver. The benchmark keepers hold back patterns drawn from a shape family that is not used in training, and compute full-wave reference results for them after the model is frozen. Published extraction measurements for a few LED chips give a second check.

The harness reports the error on the held-out patterns, the emission overlap, and the prediction time on the reference CPU node.

## What exists today

Full-wave codes give accurate answers for single patterns, but each run can take hours. Surrogates for specific pattern types have appeared in the literature, but few are released with held-out tests on new shape families. Ray-based estimates are fast but ignore the wave effects that matter for small patterns. A surrogate with honest error bars across families is still missing.

## Where to start

Pick one pattern family, such as a grid of cones or holes on a flat surface. Generate a set of full-wave runs across size, depth and spacing, using an open FDTD code. Train a small model that maps the geometry to extraction and emission angle, and hold out a tenth of the data. Then test on a different family to see where the model fails. Add uncertainty estimates, such as the spread of an ensemble, so the model says when it is unsure. Release the data with the model.

## What counts

Meeting the target needs the accuracy, emission-match and speed lines together. Partial credit goes to a model that matches full-wave results on the training family, and to a model that reports its own uncertainty and flags the new family where it fails.
