---
id: differentiable-boltzmann-solver-gradients
title: A differentiable Boltzmann solver for CMB and large-scale structure
short: A cosmology code that also reports how each prediction changes when each input changes, so fitting can use fast gradient methods.
field: cosmology
tags:
- boltzmann
- automatic-differentiation
- cmb
- gradients
- cosmology
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Parameter fits over many cosmological inputs could use gradient-based sampling, cutting the number of solver runs by a large factor.
target:
- metric: Gradient of C_ℓ^TT for ℓ ≤ 2500 with respect to each cosmological parameter, compared with central finite differences of a reference code, max relative error
  goal: ≤ 0.1%
- metric: Agreement of C_ℓ^TT, C_ℓ^EE and the matter power spectrum with a trusted Boltzmann code at the same settings, max relative difference, ΛCDM models, one 64-core CPU node
  goal: ≤ 0.2%
- metric: Wall time for one ΛCDM evaluation of all spectra together with gradients, one H100 GPU
  goal: ≤ 2 s
compute: One GPU for testing, plus a CPU reference code for checks. Gradients through a long integrator need careful memory handling.
starting_points:
- name: CLASS
  url: https://github.com/lesgourg/class_public
  note: The widely used reference Boltzmann solver to check outputs and finite differences against.
- name: JAX
  url: https://github.com/jax-ml/jax
  note: A Python library for automatic differentiation and GPU execution.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A Boltzmann solver turns a set of cosmological parameters into predictions for the cosmic microwave background (CMB) and for the large-scale pattern of matter. It does this by solving the linear equations that describe how tiny density and velocity ripples grow in an expanding universe. One evaluation is quick, but fitting a model to data needs thousands to millions of evaluations.

Most solvers return numbers only. Samplers that use gradients, such as Hamiltonian Monte Carlo, also need to know how each output changes with each input. Today those derivatives are usually estimated by finite differences, which means extra solver runs and noisy results when the step size is wrong.

The problem asks for a solver written so that derivatives come out of the same code. The gradients must match finite differences from a trusted code, and the spectra must still reach the accuracy that current survey analyses need.

## Why it matters

Cosmologists fitting survey data with Markov chain Monte Carlo would use it on day one. A gradient from the solver lets them run gradient-based sampling and Fisher forecasts without extra runs, and forecast teams could test many more parameter choices in the same time.

## The benchmark

Status: **needed**.

Reference outputs come from a trusted code run at tight precision settings, such as CLASS or CAMB at their tightest tolerances, on parameter sets drawn before the code is frozen. A held-out set of points is chosen by the benchmark keepers after freezing, including extensions the solver was not tuned on. The harness compares spectra and gradients at each point, with gradients checked against central finite differences from the reference code. Timings are measured on one H100 GPU and on one 64-core CPU node.

## What exists today

CLASS and CAMB are the standard open solvers. They are fast and accurate for ΛCDM and many extensions, but they are not built to return exact gradients, so gradient-based analyses either wrap them in finite differences or use emulators. Some research codes make parts of the calculation differentiable. As far as is known, no widely used open code does this for the full calculation at survey accuracy.

## Where to start

Start by porting the background evolution and one tight-coupling mode solver to an automatic-differentiation framework, and compare each step against CLASS output. Test gradients for a few parameters first, against finite differences from the reference. Add the line-of-sight integral and the lensing spectrum next. Use checkpointing, since the mode equations are long and storing every step is expensive on a GPU. Keep a table of which extensions are covered, so partial coverage can be reported.

## What counts

Meets the target if the spectra, the gradients and the timing all pass on the held-out set. Partial credit for accurate spectra with gradients for ΛCDM only, or for correct gradients on a subset of parameters with accurate spectra.
