---
id: cmb-likelihood-compression-fast-evaluation
title: Compressed CMB likelihood for fast parameter sampling
short: A compact description of the CMB data that lets a sampler test cosmological models in microseconds, without losing the information in the full likelihood.
field: cosmology
tags:
- cmb
- likelihood
- compression
- sampling
- cosmology
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Fits to CMB data, including extensions with many parameters, would run much faster, so more models can be tested against the same data in the same budget.
target:
- metric: Posterior means and 1-sigma widths for ΛCDM and five extensions, against the full CMB likelihood, max relative difference, 20 test datasets
  goal: ≤ 1%
- metric: Likelihood evaluation time for one parameter set, one laptop CPU core
  goal: ≤ 0.1 ms
- metric: 'Information loss: ratio of the Fisher information in the compressed likelihood to the full likelihood for a 10-parameter extension, one 64-core CPU node'
  goal: ≥ 0.99
compute: CPU work, with the full CMB likelihood code and a set of public-data runs. Several months of work for a strong team.
starting_points:
- name: Cobaya
  url: https://github.com/CobayaSampler/cobaya
  note: Runs CMB likelihoods and samplers, the usual place to test a compressed likelihood.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The CMB likelihood compares a model's power spectrum with the measured spectrum over many multipoles, with correlated errors and foreground terms. Evaluating it in full takes a noticeable fraction of a second for each model, and a sampler calls it many times. Extended models with many parameters need longer chains, so the cost multiplies.

Compression replaces the full likelihood with a small number of numbers that carry most of its information. Compressed likelihoods are used in practice, but they are usually fitted to a fixed set of models, and their accuracy for new extensions is not always checked.

The problem asks for a compressed likelihood that gives the same parameter constraints as the full likelihood for a range of extensions, is fast to evaluate, and keeps almost all of the Fisher information.

## Why it matters

Cosmologists fitting extended models to CMB data would use it on day one. Each chain for a new model then finishes in a fraction of the time, and the results match the full likelihood.

## The benchmark

Status: **needed**.

Reference constraints come from the full CMB likelihood on 20 test datasets, for ΛCDM and five standard extensions, with the datasets fixed before freezing. A held-out set of extensions not used in building the compression is chosen by the benchmark keepers after freezing. The harness compares posterior means and widths with the full likelihood, and checks the Fisher information for a 10-parameter extension. Timing is measured on one laptop CPU core.

## What exists today

Compressed CMB likelihoods are in use, built from the full likelihood with a small set of numbers. They reproduce ΛCDM closely and are used in many analyses, but their accuracy for models far from ΛCDM depends on the extension and is not always tested. A compression with a tested accuracy over a broad range of extensions is not yet standard.

## Where to start

Start with ΛCDM, and build a compressed likelihood from the full one by fitting the spectrum band powers and their covariance. Check the posterior against the full likelihood. Then add the extensions one at a time, and test whether the compression still holds. Compute the Fisher information for each to find where the compression loses information.

## What counts

Meets the target if all three lines pass on the held-out extensions. Partial credit for ΛCDM and two extensions matched, or for the speed line met with the information line missed.
