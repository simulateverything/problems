---
id: active-learning-surrogate-sampler-expensive-likelihood
title: Active-learning surrogate sampler for expensive cosmology likelihoods
short: A sampler that learns where the likelihood matters as it runs, so that a cosmology posterior is found with far fewer calls to the expensive model.
field: cosmology
tags:
- mcmc
- surrogate
- active-learning
- sampling
- likelihood
difficulty: 27
benchmark: needed
status: open
reviewed: false
unlocks: Analyses of costly models, such as full simulations or slow solvers, could finish in days rather than months, which makes more model choices testable.
target:
- metric: Posterior mean and width for 10 cosmological parameters against a reference from a standard MCMC run with the full likelihood, max relative difference, 20 test problems
  goal: ≤ 2%
- metric: Number of full-likelihood calls needed to reach the accuracy line, relative to a standard MCMC run on the same problem
  goal: ≤ 0.1
- metric: Evidence (marginal likelihood) estimate against the reference, absolute difference in log evidence, 20 test problems, one 64-core CPU node
  goal: ≤ 0.5
compute: CPU work with the full likelihood for the reference runs. A few weeks of work for a strong engineer.
starting_points:
- name: Cobaya
  url: https://github.com/CobayaSampler/cobaya
  note: A framework that runs standard cosmology samplers, to compare against.
- name: emcee
  url: https://github.com/dfm/emcee
  note: A simple sampler to build the surrogate loop on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Sampling a cosmological posterior means evaluating the likelihood at many parameter points. Each evaluation can be slow, because it runs a Boltzmann solver, a simulation or a full data analysis. Standard samplers need many thousands of such calls, which can be too costly for expensive models.

A surrogate model, such as a Gaussian process, learns the likelihood from a few evaluations and points the next ones to where they help most. This is active learning. It can reduce the number of expensive calls, but the surrogate has to be accurate in the region that carries the posterior, and it must not miss a second mode.

The problem asks for a sampler that combines a surrogate with active learning, finds the posterior and the evidence with far fewer calls than a standard sampler, and checks its own accuracy.

## Why it matters

Cosmologists analysing expensive models would use it on day one. They get the same constraints and evidence values for a fraction of the cost, which makes model comparisons practical.

## The benchmark

Status: **needed**.

Reference posteriors and evidences come from a standard MCMC or nested-sampling run with the full likelihood, on 20 test problems chosen before freezing. A held-out set of problems with different dimensions and multimodal shapes is chosen by the benchmark keepers after freezing. The harness compares posterior means, widths and log evidence, and counts full-likelihood calls against the standard run. Evidence timing is measured on one 64-core CPU node.

## What exists today

Surrogate-assisted samplers exist in research and in some cosmology tools, and they reduce the calls for smooth, low-dimensional posteriors. Their accuracy for ten or more parameters, and for multimodal posteriors, is less well established. Evidence estimates from surrogates are harder to validate. A general sampler with checked accuracy on high-dimensional and multimodal problems is not yet standard.

## Where to start

Start with a two-parameter Gaussian likelihood, and build the surrogate loop around a standard sampler. Add an acquisition rule that chooses the next point by its expected gain in the posterior. Test on a known correlated Gaussian first. Then add dimensions and a bimodal case, and check the evidence against nested sampling.

## What counts

Meets the target if all three lines pass on the held-out problems. Partial credit for the posterior accuracy met at ten parameters only, or for call reduction met on unimodal problems only.
