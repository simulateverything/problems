---
id: monte-carlo-model-covariance-parameter-sampling
title: Covariance matrices for nuclear models by parameter sampling
short: A tool that turns the uncertainty in a nuclear reaction model's parameters into a covariance matrix for its cross sections.
field: nuclear
tags:
- covariance
- monte-carlo
- nuclear-data
- uncertainty
- reaction-models
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Evaluated cross sections could ship with covariances that come from the model itself, so that users can propagate uncertainty into reactor and shielding calculations.
target:
- metric: Standard deviations of cross sections from the sampled covariance vs. the spread of published evaluations, neutron-induced reactions, energies up to 20 MeV
  goal: Within a factor of 1.5 for ≥ 80% of channels
- metric: Wall time for a covariance for one target nucleus with 500 samples, one 64-core CPU node
  goal: ≤ 12 hours
- metric: 'Test: the covariance matrix is positive semi-definite and the correlations are reproduced on a shared test case'
  goal: Pass
compute: Hundreds of reaction-model runs per target, each with sampled parameters, on a CPU node. Needs a reaction code and a parameter prior.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Evaluated nuclear data libraries give cross sections with uncertainties and the correlations between them. Many of these uncertainties come from the reaction model used in the evaluation. A common way to get them is to sample the model's parameters from their prior, run the model for each sample, and read the spread of the results. This gives a full covariance matrix, but the sampling is costly, and the choice of priors strongly shapes the answer. The problem asks for an open tool that samples the parameters of a standard reaction model, produces a covariance matrix for the main reaction channels, and checks it against the spread found in published evaluations.

## Why it matters

Reactor and shielding groups use covariances to estimate the uncertainty of their predictions, and they need them to be consistent across channels. On day one, a user generates the covariance for one target nucleus and propagates it to a simple reactor quantity.

## The benchmark

Status: **needed**.

Reference values are the spread of cross sections in published evaluations for neutron-induced reactions on a set of target nuclei up to 20 MeV. The benchmark fixes the target nuclei and the parameter priors before the freeze. A held-out set of targets, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports the ratio of standard deviations, the correlation test, and the run time on one 64-core CPU node.

## What exists today

Monte Carlo sampling of reaction-model parameters is used in several evaluation projects, and it gives covariances that are broadly consistent with published ones for many channels. The results depend strongly on the priors and on how many samples are used. Few open tools package the workflow for general use, and the correlations between reaction channels are often not checked against a reference.

## Where to start

Take one target nucleus with a well-studied neutron cross section, and set up a standard reaction model with a small set of key parameters. Sample the parameters from simple priors, and run the model for each sample. Compare the spread of the total cross section with a published evaluation. Add the other channels and their correlations, and check how many samples are needed for stable results. Then test on a held-out target.

## What counts

The target is met when at least 80% of held-out channels have standard deviations within a factor of 1.5 of the reference spread, the covariance is positive semi-definite, and a target runs within the time limit. Partial credit goes to a correct covariance for the total cross section of one target.
