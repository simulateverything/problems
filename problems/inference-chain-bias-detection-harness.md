---
id: inference-chain-bias-detection-harness
title: Test harness that catches bias in cosmological inference pipelines
short: A set of tests that feeds known inputs through a full analysis pipeline and flags any step that shifts the answer.
field: cosmology
tags:
- inference
- pipeline-testing
- bias
- coverage
- cosmology
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Analysis teams could check their whole chain, from simulation to constraint, before unblinding data, which catches errors that single-step tests miss.
target:
- metric: Recovery of the input parameters on 500 mock datasets with known truth, max bias in the posterior mean in units of the posterior width
  goal: ≤ 0.1σ
- metric: Detection rate of injected bugs (for example a wrong sign, a wrong prior or a mis-scaled covariance) in a test set of 50 planted errors, one 64-core CPU node
  goal: ≥ 95% detected
- metric: Run time for the full harness on one 64-core CPU node, for a pipeline with a sampler and a likelihood
  goal: ≤ 24 h
compute: CPU cluster time for the mock runs, with an existing sampler and likelihood. A few weeks of work for a strong engineer.
starting_points:
- name: Cobaya
  url: https://github.com/CobayaSampler/cobaya
  note: A common framework for cosmological likelihoods and samplers, to be tested with the harness.
- name: emcee
  url: https://github.com/dfm/emcee
  note: A simple sampler that is useful for checking the harness on small problems.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A cosmological analysis is a chain of steps. Simulations or theory predictions feed a likelihood, a sampler explores it, and the output is summarized as constraints. An error at any step, such as a wrong prior, a sign flip or a mis-scaled covariance, can shift the answer without any warning.

Unit tests catch some of these errors, but most only check a single step. What matters is the output of the whole chain, which should recover known truths on simulated data with the stated coverage.

The problem asks for a test harness that runs a full analysis on mock datasets with known truth, reports any bias in units of the posterior width, and detects a set of planted errors reliably.

## Why it matters

Survey analysis teams would use it on day one, before unblinding a real dataset. It gives a checked answer to the question of whether the pipeline can be trusted, and what its bias is.

## The benchmark

Status: **needed**.

The harness is tested on a set of 500 mock datasets with known input parameters, generated before freezing. A set of 50 planted errors is chosen by the benchmark keepers after freezing, with each error hidden from the authors. The harness reports the recovered parameters in units of the posterior width and the number of planted errors detected. Run time is measured on one 64-core CPU node for a pipeline with a sampler and likelihood.

## What exists today

Survey collaborations run internal validation on their pipelines, usually with a set of mock datasets and a checklist. These are effective but tied to each pipeline, and the planted-error tests are not standard. Public frameworks provide the steps but not a general validation suite. A shared, public harness with a fixed detection test is not in common use.

## Where to start

Start with a simple pipeline, such as a two-parameter Gaussian likelihood and emcee, and build the harness to generate mock data, run the analysis and report the bias. Add planted errors one at a time, such as a wrong prior bound and a mis-scaled covariance, and check that each is flagged. Then move to a full cosmology pipeline and repeat.

## What counts

Meets the target if all three lines pass on the hidden planted errors. Partial credit for recovery and bias checks on a simple pipeline only, or for detection of a subset of error types.
