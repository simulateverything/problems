---
id: field-level-cosmology-inference
title: Field-level inference of cosmological parameters from survey volumes
short: A method that infers cosmological parameters from the full three-dimensional galaxy map instead of summary statistics, with a check that it does not miss information.
field: cosmology
tags:
- field-level-inference
- bayesian
- galaxy-surveys
- gradients
- cosmology
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: Surveys could extract all the information in the galaxy map, which summary statistics leave out, and tighten constraints on the cosmological parameters without new data.
target:
- metric: Posterior mean and width for Ω_m and σ8 from field-level inference against the reference from a full analysis on 100 mock volumes, max relative difference
  goal: ≤ 5%
- metric: Information gain over the power spectrum alone for the same mocks, ratio of posterior widths, 100 mock volumes
  goal: ≤ 0.8
- metric: Wall time for one inference run on a box of 256³ cells, one H100 GPU
  goal: ≤ 24 h
compute: GPU time for the forward model and gradient calculations, plus a set of mock volumes. A multi-year effort for a team.
starting_points:
- name: JAX
  url: https://github.com/jax-ml/jax
  note: Provides the automatic differentiation and GPU execution needed for gradient-based field-level sampling.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most cosmology compresses a galaxy survey into summary statistics, such as the power spectrum, before fitting parameters. Compression can throw away information, because much of the cosmological signal sits in non-Gaussian structure, such as the shapes of filaments and the locations of the densest peaks.

Fitting the full map is possible in principle: the posterior is a function of the initial density field and the parameters, and the map is a deterministic function of both. Sampling this posterior needs gradients through a forward model of gravitational evolution and of the galaxy bias, and the dimension is very large.

The problem asks for a field-level inference method that samples the posterior over a survey-sized box, recovers the parameters with a checked accuracy, and gains information over the power spectrum on mock volumes.

## Why it matters

Cosmologists fitting survey volumes would use it on day one. A method that uses all the information in the map would give tighter constraints from the same survey, which is worth a lot for the final analysis.

## The benchmark

Status: **needed**.

Reference constraints come from a full analysis on 100 mock volumes with a known input cosmology, generated from N-body simulations before freezing. A held-out set of volumes with different cosmologies and galaxy bias is chosen by the benchmark keepers after freezing. The harness compares posterior means and widths for Ω_m and σ8, and measures the width ratio against a power-spectrum analysis of the same mocks. Timing is measured on one H100 GPU for a 256³ box.

## What exists today

Field-level inference has been demonstrated for simplified forward models and small volumes, using differentiable simulators and Hamiltonian sampling. Results are encouraging for those cases, but the methods have not been run on survey-sized volumes with a realistic galaxy bias model, and their robustness to model error is not yet established. A validated method at survey scale is not yet standard.

## Where to start

Start with a small box and a simplified galaxy bias model. Build a differentiable forward model of the initial density field and its evolution, and check its gradients against finite differences. Run Hamiltonian sampling on the initial field for a fixed cosmology, and then add the parameters. Compare the width ratio against the power-spectrum analysis of the same mocks, and then increase the box size.

## What counts

Meets the target if all three lines pass on the held-out volumes. Partial credit for correct parameter recovery on small boxes, or for information gain shown with a simplified bias model only.
