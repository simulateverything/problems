---
id: neural-functional-correction-physics-constraints
title: Neural corrections to a nuclear density functional
short: A learned correction to a standard functional that stays within physical limits, and comes with an estimate of its own error.
field: nuclear
tags:
- machine-learning
- density-functional
- emulator
- physics-constraints
- uncertainty
difficulty: 65
benchmark: needed
status: open
reviewed: false
unlocks: Global predictions could be improved without giving up the physics of the functional, and each improvement would come with a measured error.
target:
- metric: Binding energy error of the corrected functional vs. measured masses, held-out nuclei
  goal: ≤ 1 MeV mean absolute error
- metric: Limit of the correction in symmetric nuclear matter at saturation density vs. the uncorrected functional
  goal: ≤ 0.5 MeV per nucleon change
- metric: Time to evaluate the corrected functional on a chart of 2000 nuclei, one H100 GPU
  goal: ≤ 10 min
compute: Training a small neural network on mean-field outputs and masses, then many fast evaluations. Needs a mean-field code, mass data, and a GPU for training.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Standard nuclear energy functionals are simple and fast, but they miss some features of the data. Machine learning can fit the missing part, yet a flexible correction can break known physics, such as the behaviour of nuclear matter, and it gives no clear error bar. The problem asks for a correction to a standard functional, built from a learned model with built-in physical constraints. The correction must improve masses and radii for held-out nuclei, keep known limits fixed, and come with an error estimate that tells users where it should not be trusted.

## Why it matters

Groups that make global predictions for astrophysics and for reactor and decay studies would use the corrected functional where the standard one is weak. On day one, a user evaluates the corrected masses for a set of nuclei of interest and checks the error estimate.

## The benchmark

Status: **needed**.

Reference data are measured masses and radii from standard compilations, and known limits of nuclear matter from established calculations. The benchmark fixes the training nuclei and the constraints before the freeze. A held-out set of nuclei, chosen by the benchmark keepers after the freeze, is used for the final score, and nuclei far from the training data are used to test the error estimate. The harness reports mass errors, constraint violations, and run time on one H100 GPU.

## What exists today

Machine-learning corrections to mean-field models have been tested on masses and radii, and in several cases they reduce errors on held-out data. Many such corrections ignore the physical limits, and their behaviour far from the training data is unknown. Error estimates are rarely provided. No open, constrained correction with a validated error estimate is widely used.

## Where to start

Start from one standard functional and its masses on the training nuclei. Train a small model to predict the residual, with a penalty that enforces the nuclear-matter limit. Check the correction on held-out nuclei and on nuclei far from the training set. Add an ensemble or a Bayesian layer to get an error estimate, and check whether the estimate covers the real errors. Keep the model small enough to run quickly on the chart.

## What counts

The target is met when held-out mass errors are within 1 MeV on average, the nuclear-matter limit is kept within the stated change, and the chart evaluation is fast. Partial credit goes to a correction that meets the mass goal on nuclei near the training set, with the error estimate checked on the held-out ones.
