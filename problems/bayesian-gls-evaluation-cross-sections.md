---
id: bayesian-gls-evaluation-cross-sections
title: Bayesian evaluation of cross sections with full covariance
short: A method that combines measurements and a reaction model into one evaluated cross section, with a full covariance matrix.
field: nuclear
tags:
- bayesian-evaluation
- covariance
- generalized-least-squares
- nuclear-data
- cross-sections
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Evaluated cross sections would combine model and data in a way that is consistent across energies, reactions and libraries, rather than being patched by hand.
target:
- metric: Evaluated cross section vs. a held-out set of measurements not used in the evaluation, neutron-induced reactions up to 20 MeV
  goal: Within stated uncertainty for ≥ 85% of points
- metric: Wall time for one evaluation of a reaction channel with a full covariance, one 64-core CPU node
  goal: ≤ 24 hours
- metric: 'Test: the posterior covariance agrees with the sampled covariance from a reference method on a shared test case'
  goal: ≤ 20% difference in standard deviations
compute: Large matrix operations on the covariance of the data and the model, for each channel. Needs a reaction code, a compiled measurement set, and a covariance prior.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An evaluated cross section is a best estimate that combines a reaction model with measured data. Evaluators use methods such as generalized least squares to do this, and the result depends on how the uncertainties and their correlations are handled. Measured data sets often disagree, with normalization differences that are hard to model. Errors in these inputs spread into the evaluated values in ways that are hard to track. The problem asks for a Bayesian evaluation tool that combines a model and the measurements into one cross section with a full covariance, handles normalization uncertainties explicitly, and predicts held-out data correctly.

## Why it matters

Nuclear data evaluators would use the tool to produce evaluated files for libraries used in reactor and shielding design. On day one, a user evaluates one reaction channel for one target and compares the result with a held-out data set.

## The benchmark

Status: **needed**.

Reference data are measured neutron cross sections for a set of target nuclei up to 20 MeV, split into a training part and a held-out part chosen by the benchmark keepers after the freeze. The reference covariance comes from an established sampling method on the same test case. The harness reports coverage of the held-out points, the covariance agreement, and the run time on one 64-core CPU node.

## What exists today

Generalized least-squares and Bayesian methods are standard in nuclear data evaluation. They produce consistent results when the inputs are well documented, and they are used in major library projects. The methods are complex and the tools are largely in-house. Handling of normalization uncertainties and inconsistent data sets remains a source of disagreement between evaluations.

## Where to start

Take one reaction channel with a few measured data sets and a simple reaction model. Build the covariance of the model and the data, and compute the generalized least-squares update. Check the result against held-out measurements. Add the normalization uncertainties as parameters, and test how they change the posterior. Compare the covariance with a sampling reference, and report differences. Then extend to a second channel that shares parameters with the first.

## What counts

The target is met when at least 85% of held-out points fall within the stated uncertainty, the covariance agrees within 20% on the test case, and a channel fits the time limit. Partial credit goes to a correct evaluation of one channel with normalization handled, documented against the held-out data.
