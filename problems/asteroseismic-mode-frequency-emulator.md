---
id: asteroseismic-mode-frequency-emulator
title: Fast emulator for stellar pulsation frequencies
short: A learned model that predicts a star's pulsation frequencies from its interior properties, almost instantly.
field: astrophysics
tags:
- asteroseismology
- emulator
- surrogate-model
- pulsation
- machine-learning
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Asteroseismic fits could run on whole catalogues of stars, because the slow mode calculation would be replaced by a lookup that costs milliseconds.
target:
- metric: Mean absolute error in p-mode frequency vs GYRE, radial orders 10–30, held-out models
  goal: ≤ 0.5 µHz
- metric: Fraction of held-out models with frequency error under 1%
  goal: ≥ 95%
- metric: Time per model, one laptop CPU
  goal: ≤ 10 ms
compute: Generating training data uses GYRE on a CPU cluster for a few hundred CPU-days. Training the network takes one GPU for a day or two. Inference runs on a laptop.
starting_points:
- name: GYRE
  url: https://gyre.readthedocs.io
  note: An open oscillation code that computes the pulsation modes used as training labels.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Stars ring like bells. Their surface shows tiny brightness wiggles that come from sound waves and gravity waves trapped inside. The frequencies of these waves depend on the star's interior structure, so measured frequencies can reveal things that are otherwise hidden, such as the size of the core and how fast the star rotates. To find the interior, researchers compare measured frequencies with predictions from many stellar models. Each prediction needs a careful calculation of the oscillation modes, which is slow. An emulator would learn the mapping from model inputs, such as mass, age, metallicity and mixing length, to the full set of frequencies. Once trained, it should be far faster than the calculation it copies, and it should know when it is outside the range where it can be trusted.

## Why it matters

Asteroseismology groups fitting thousands of red giants from space telescope data need frequencies for every trial model. An accurate emulator lets them run a full Bayesian fit on a laptop instead of a cluster.

## The benchmark

Status: **needed**.

Training models come from GYRE calculations on a grid of stellar models with published physics. A held-out set of models, with parameters drawn from a different random design and computed after the emulator is frozen, forms the test. The harness reports frequency error against GYRE for p and g modes, the fraction of models within the error band, the emulator's flag rate on out-of-range inputs, and timing on one CPU core.

## What exists today

GYRE computes pulsation modes accurately, but each model takes seconds to minutes depending on the number of modes. Several research groups have trained neural networks on specific model grids, typically for radial modes of red giants. These are accurate within their training range but are rarely tested across the full Hertzsprung–Russell diagram, and few report how they fail outside it.

## Where to start

Start with a single stellar class, such as red giants, and a narrow range of masses. Use a physics-informed input set, such as the logarithm of the surface gravity and the dimensionless mode order, and predict the frequency shift from a reference model rather than the raw frequency. Add an uncertainty estimate, for example from an ensemble of networks. Expand the parameter range only after the narrow case meets the target.

## What counts

Meeting the target means predicting p-mode frequencies to within 0.5 µHz on held-out models, with 95% of models within 1%, at 10 ms per model on a laptop CPU. Partial credit goes to a correct emulator for radial modes only, or one that meets accuracy on red giants but not on main-sequence stars.
