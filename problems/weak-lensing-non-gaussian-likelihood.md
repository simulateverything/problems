---
id: weak-lensing-non-gaussian-likelihood
title: Non-Gaussian likelihood for weak lensing cosmic shear
short: A better likelihood for weak lensing data than the common Gaussian assumption, so that cosmology constraints from shear are not biased by its shape.
field: cosmology
tags:
- weak-lensing
- likelihood
- non-gaussian
- cosmic-shear
- statistics
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Shear surveys could report constraints that use the full non-Gaussian structure of the data, which matters for the tails and for the final error bars.
target:
- metric: Posterior mean of S8 and Ω_m from the likelihood against the reference from a simulation-based analysis on 1000 mock surveys, max relative difference
  goal: ≤ 0.5%
- metric: Credible interval width in S8 against the reference, max relative difference, 1000 mock surveys
  goal: ≤ 5%
- metric: Wall time for one likelihood evaluation of a full shear data vector, one laptop CPU core
  goal: ≤ 0.1 s
compute: A set of simulated surveys for the reference, plus CPU time for the likelihood. A year or more for a strong team.
starting_points:
- name: Cobaya
  url: https://github.com/CobayaSampler/cobaya
  note: A framework for running likelihoods and samplers on cosmology data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Weak lensing measures the shapes of many galaxies. The usual likelihood treats the measured shear statistics as Gaussian, with a covariance that depends on the cosmology. Real shear statistics are not Gaussian, especially on small scales, where nonlinear clustering makes the distribution skewed and heavy-tailed.

The Gaussian assumption can shift the inferred amplitude of clustering, and it can make the error bars too small in the tails. Simulations show these effects, but a full simulation-based analysis is costly for each new survey design.

The problem asks for a likelihood for the shear statistics that accounts for the non-Gaussian structure, that is fast enough for a sampler, and that gives the same constraints as a simulation-based analysis on mock surveys.

## Why it matters

Teams analysing weak lensing surveys would use it on day one. Their constraints on the clustering amplitude would be checked against the full non-Gaussian answer, not against an assumption.

## The benchmark

Status: **needed**.

Reference constraints come from a simulation-based analysis of 1000 mock surveys built from N-body simulations, with the survey setup fixed before freezing. A held-out set of mock surveys with cosmologies not used for training is chosen by the benchmark keepers after freezing. The harness compares the posterior means and widths for S8 and Ω_m with the reference, and times one likelihood evaluation on one laptop CPU core.

## What exists today

Most weak lensing analyses use the Gaussian likelihood with a covariance from simulations, and they are accurate for many purposes. Non-Gaussian corrections, such as higher-order statistics and simulation-based likelihoods, exist in research papers. They are costly, tested on few mock surveys, and not yet in the standard analysis chain. A fast, validated non-Gaussian likelihood is not yet standard.

## Where to start

Start with the Gaussian likelihood and measure its bias on a set of mock surveys against the simulation-based reference. Add a correction for the skewness of the shear statistics, fitted on the mocks. Test whether the constraints on S8 and Ω_m move towards the reference. Extend to the full data vector and test on held-out surveys.

## What counts

Meets the target if all three lines pass on the held-out mocks. Partial credit for the posterior mean matched with the width line missed, or for the correction working on large scales only.
