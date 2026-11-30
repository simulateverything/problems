---
id: simulation-based-inference-global-fit
title: Simulation-based inference for global fits with intractable likelihoods
short: Some models have no simple likelihood to write down, and this tool estimates the parameter constraints directly from simulated data.
field: particle
tags:
- simulation based inference
- global fit
- posterior
- machine learning
- bsm
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Models whose predictions are only available from simulations could be fitted to data in the same way as models with analytic likelihoods, so fewer models are left out of global fits.
target:
- metric: Coverage of the 68 % posterior region for 10³ fresh simulated data sets with known true parameters
  goal: ≥ 66 % and ≤ 70 %
- metric: Coverage of the 95 % posterior region for the same 10³ fresh simulated data sets
  goal: ≥ 93 % and ≤ 97 %
- metric: Agreement of the posterior mean with a reference Markov chain Monte Carlo run on the same data, for a benchmark model with an analytic likelihood, measured in units of the posterior width
  goal: ≤ 0.2
- metric: Time to produce a posterior for one data set from the trained model, one H100 GPU
  goal: ≤ 1 s
compute: A GPU cluster for training on several million simulated samples, and a simulator for the new-physics model. An attempt is several months of work.
starting_points:
- name: dynesty
  url: https://github.com/joshspeagle/dynesty
  note: A nested sampling package that provides a reference posterior for models with analytic likelihoods.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A global fit compares a model with data by computing a likelihood. For many new-physics models, the predictions come from a simulation that is too slow or too complex to write as a formula, so the likelihood cannot be evaluated directly. In these cases, a fit can only be done by running the simulation many times.

Simulation-based inference trains a neural network on pairs of parameters and simulated data. The network learns to estimate the posterior distribution of the parameters given the observed data. The estimates must be calibrated, so that a 68 % region really contains the true value in about 68 % of cases. A badly trained network can give confident but wrong constraints.

The task is to build a simulation-based inference method that gives calibrated posteriors for a multi-parameter new-physics model, and that agrees with a reference fit on a model where the likelihood is known.

## Why it matters

Model builders who rely on detailed simulations of new physics can use the method to fit their models to data. On day one, a team could train the method on its simulator and check the calibration on test simulations.

## The benchmark

Status: **needed**.

A benchmark model with an analytic likelihood is used to compare the method with a reference posterior from a nested sampler. For the calibration test, 10³ data sets are generated from known true parameters after the method is frozen. The harness reports the coverage of the posterior regions and the agreement with the reference.

Speed is measured on one NVIDIA H100 GPU for a single data set.

## What exists today

Simulation-based inference methods based on neural density estimators are in use in several fields. They are often well calibrated for low-dimensional problems, but their coverage can degrade in many parameters or with few simulations. Applications to global new-physics fits are at an early stage, and a method that is checked for calibration at this scale is not yet established.

## Where to start

Start with the benchmark model, where the reference posterior is known, and train a neural posterior estimator on simulated data. Check its calibration with coverage tests on fresh data sets. Then add more parameters and compare with the reference. Look at the coverage in each parameter and at the number of simulations needed. Test the trained model on data sets generated after it is frozen.

## What counts

A solution meets the target if its coverage is in the stated ranges, its posterior mean agrees with the reference within 0.2 posterior widths, and it meets the timing goal. Partial credit is given for a method that is calibrated on a model with a few parameters, with the full parameter set reported.
