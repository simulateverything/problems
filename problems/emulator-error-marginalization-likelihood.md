---
id: emulator-error-marginalization-likelihood
title: Propagating emulator error into cosmological likelihoods
short: A method that accounts for the error of a fast emulator inside the likelihood, so that the constraints are not too narrow when the emulator is imperfect.
field: cosmology
tags:
- emulator-error
- likelihood
- marginalization
- uncertainty
- cosmology
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Analyses that use emulators could quote honest error bars, which would remove a source of hidden overconfidence in published constraints.
target:
- metric: 'Coverage of the marginalized error model: fraction of 500 test datasets whose true parameters lie in the 68% region, one 64-core CPU node, must not fall below nominal'
  goal: ≥ 66%
- metric: Shift of the posterior mean caused by the error model, against a reference analysis with the full solver on 50 test datasets, max difference in units of posterior width
  goal: ≤ 0.2σ
- metric: Overhead of the error term per likelihood call, compared with the emulator call alone, one laptop CPU core
  goal: ≤ 1.5x
compute: CPU work, with the emulator and the full solver for training and reference. A few months of work for a strong engineer.
starting_points:
- name: emcee
  url: https://github.com/dfm/emcee
  note: A simple sampler for testing the effect of an error term on posteriors.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Emulators stand in for slow solvers, and they make errors. If an emulator is wrong by a small amount in some part of parameter space, the likelihood built on it can be too narrow there. The constraints then look tighter than the data justify, and the error is hard to see in the final result.

The standard approach is to check the emulator against the full solver and add its typical error to the data covariance. That is simple, but a typical error can be wrong in the tails, and it ignores how the error varies with parameter values.

The problem asks for a method that carries the emulator error into the likelihood, including its dependence on the parameters, so that the posterior coverage matches the nominal level on test datasets.

## Why it matters

Teams using emulators to analyse survey data would use it on day one. Their constraints would then be honest about the emulator's own error, which a referee or a later analysis can check.

## The benchmark

Status: **needed**.

The reference is a full analysis with the solver itself on 50 test datasets, with the emulator and the solver fixed before freezing. A held-out set of 500 datasets is drawn by the benchmark keepers after freezing, with parameters across and beyond the emulator's training range. The harness measures the 68% coverage and the shift of the posterior mean relative to the reference. Timing is measured on one laptop CPU core.

## What exists today

Emulator error is usually added as a fixed term to the covariance, or ignored. Some work models the emulator error as a Gaussian process, and this is used in a few analyses. The effect on coverage is seldom tested on held-out datasets, and the parameter dependence of the error is often left out. A method that is tested for coverage across the prior is not yet standard.

## Where to start

Start with one emulated statistic and a known error from the full solver, and add the error as a fixed covariance term. Test the coverage on synthetic datasets. Then model the error as a function of parameters, using a Gaussian process fitted to the emulator residuals. Repeat the coverage test, and check how the cost per likelihood call changes.

## What counts

Meets the target if all three lines pass on the held-out datasets. Partial credit for the fixed-error term meeting the coverage line only, or for the parameter-dependent error at the centre of the prior only.
