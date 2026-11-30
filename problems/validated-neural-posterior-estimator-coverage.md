---
id: validated-neural-posterior-estimator-coverage
title: Neural posterior estimators with validated coverage
short: A machine-learning method that gives parameter constraints directly from simulations, with a test that shows whether its error bars can be trusted.
field: cosmology
tags:
- simulation-based-inference
- neural-posterior
- coverage
- machine-learning
- cosmology
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Survey analyses could use simulation-based inference for models where a likelihood is too hard to write down, with error bars that a referee can check.
target:
- metric: 'Coverage: fraction of held-out simulated datasets whose true parameters fall inside the 68% and 95% posterior regions, deviation from nominal coverage, 1000 datasets, one H100 GPU'
  goal: ≤ 2 percentage points
- metric: Posterior mean error against the reference posterior from an exact or nested-sampling analysis, max relative difference in the 1-sigma width, 20 test datasets
  goal: ≤ 5%
- metric: Wall time to produce the posterior for one dataset after training, one laptop CPU core
  goal: ≤ 1 s
compute: A GPU for training on a simulation set of millions of mock datasets, plus a reference sampler for test cases. A year or more for a team.
starting_points:
- name: sbi
  url: https://github.com/sbi-dev/sbi
  note: A Python library for simulation-based inference with neural posterior estimators.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Simulation-based inference skips the likelihood. A simulator generates a fake dataset for a set of parameters, and a neural network learns the map from datasets to posterior distributions. This is useful when the likelihood is too hard to write down, for example when the data are non-Gaussian or the model is a full simulation.

The weak point is trust. A network can give narrow error bars that are simply wrong for data it has not seen. Coverage tests, which check that the true values fall inside the stated regions at the stated rate, can catch this, but they are often run only once, on a few cases.

The problem asks for a neural posterior estimator for a cosmology problem whose coverage holds across held-out simulations, whose widths match a reference posterior, and which is fast enough to use after training.

## Why it matters

Cosmologists analysing survey data with complex simulators would use it on day one. They get constraints in seconds, and a coverage check that a referee can run.

## The benchmark

Status: **needed**.

The reference posteriors come from an exact likelihood where one exists, and from nested sampling on a set of test datasets otherwise. The simulator and parameter priors are fixed before freezing. A held-out set of 1000 simulated datasets, drawn by the benchmark keepers after freezing with some parameter values outside the training set, is used for coverage. The harness measures the coverage at 68% and 95%, compares the widths with the reference, and times one posterior on one laptop CPU core.

## What exists today

Neural posterior estimation and related methods are used in cosmology for simple and moderately complex models, with tools that make training practical. Coverage checks are often reported for a few hundred datasets, and there is no common standard for when a network is trustworthy outside its training range. A method that combines a validated coverage check with posterior widths that match a reference, for a full cosmology problem, is not yet standard.

## Where to start

Start with a simple two-parameter cosmology problem that has an exact likelihood, and train a neural posterior estimator on simulated datasets. Check coverage on held-out datasets, and compare the widths with the exact posterior. Then add a more complex simulator and nested-sampling references. Use the coverage results to decide when to retrain.

## What counts

Meets the target if all three lines pass on the held-out set. Partial credit for coverage met on a simple problem with a full cosmology case missed, or for widths matched on the exact-likelihood case only.
