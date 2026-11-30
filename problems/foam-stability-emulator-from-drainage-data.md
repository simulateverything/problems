---
id: foam-stability-emulator-from-drainage-data
title: A learned stand-in for slow foam stability simulations
short: A fast trained model that predicts how long a foam lasts, learned from many slow computer simulations.
field: soft-matter
tags:
- foam
- surrogate
- emulator
- machine-learning
- stability
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Formulators could screen hundreds of surfactant mixtures in minutes, and send only the best few to the slow simulator or to the lab.
target:
- metric: Foam half-life prediction against the slow reference simulator on 500 held-out parameter sets, mean absolute error on log of half-life
  goal: ≤ 0.2 in log10 units
- metric: Ranking accuracy of the top 10 surfactant mixtures, against the reference simulator on held-out mixtures
  goal: At least 8 of the true top 10 recovered
- metric: Prediction time for 10 000 parameter sets, one laptop CPU
  goal: ≤ 10 s
compute: Training data is generated once with a reference simulator, which needs a few thousand runs on a CPU cluster. Training the emulator takes a few hours on one GPU. Prediction runs on a laptop CPU.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Foam stability depends on many things at once: surfactant type and amount, liquid viscosity, bubble size, and the way the films drain and rupture. Slow, physics-based simulations can capture this, but a single run may take hours, and a formulation search needs thousands of runs. A quick answer is needed while the chemist is still choosing ingredients.

An emulator is a fast statistical model trained on the output of a slow simulator. It learns the map from inputs to foam half-life, and it can be checked against held-out runs. The risk is that an emulator can look accurate on the training range and fail in a new region of ingredients, such as an unusual surfactant or a very high salt level.

The ask is a trained emulator, with its training data and method, that predicts foam half-life for a range of surfactants. It should match the slow simulator on held-out cases, rank the best mixtures correctly, and report when a prediction is outside its training range.

## Why it matters

Formulation chemists would use it on day one to shortlist surfactant blends before running slow simulations or lab tests. It turns a months-long search into a question of days.

## The benchmark

Status: **needed**.

The reference is a validated slow foam drainage and coarsening simulator. Training data comes from a fixed design of parameter sets. The held-out test has 500 parameter sets, drawn after the emulator is frozen, with a few deliberately outside the training range. The harness reports the error in log half-life, the ranking of the top 10 mixtures, and the prediction time on the reference laptop. Out-of-range cases are scored separately, and must be flagged.

## What exists today

Simple empirical correlations for foam stability exist, and they are fast but often fail for new surfactants. Some research groups train machine-learning models on foam data, but these models are seldom released with the data and the range checks. A general, open emulator with tested out-of-range flags is not widely available.

## Where to start

Generate a design of parameter sets covering surfactant type, concentration, viscosity and bubble size, and run the slow simulator on it. Train a simple model first, such as a Gaussian process or gradient-boosted trees, and compare it with a small neural network. Measure errors on a separate validation set, and add an uncertainty estimate to each prediction. Keep the final test set untouched until the method is chosen.

## What counts

An emulator that meets all three lines earns full credit. Partial credit goes to an accurate emulator that meets the first line but not the ranking line, or to a correct method that meets the accuracy line only inside its training range.
