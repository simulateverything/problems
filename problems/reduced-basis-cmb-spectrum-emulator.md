---
id: reduced-basis-cmb-spectrum-emulator
title: A fast reduced-basis emulator for CMB power spectra
short: A small mathematical model that reproduces CMB spectra across a range of parameters almost instantly, built from a set of full solver runs.
field: cosmology
tags:
- emulator
- cmb
- reduced-basis
- surrogate
- spectra
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Parameter scans and sampling chains would take a small fraction of the time, so analyses could explore more extensions and priors on the same budget.
target:
- metric: Max relative error of C_ℓ^TT, C_ℓ^EE and C_ℓ^TE for ℓ ≤ 2500 against CLASS at full precision, over 10⁴ held-out ΛCDM models inside the prior
  goal: ≤ 0.1%
- metric: Evaluation time for all three spectra, one laptop CPU core
  goal: ≤ 1 ms
- metric: Max relative error of C_ℓ^TT for ℓ ≤ 2500 on ΛCDM models with parameters 20% beyond the prior edges, against CLASS
  goal: ≤ 0.5%
compute: Mostly CPU. Needs a training set of several thousand full solver runs, which costs CPU-days on a cluster. A few weeks of work for a strong engineer.
starting_points:
- name: CLASS
  url: https://github.com/lesgourg/class_public
  note: Generates the full-precision training and test spectra.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A Boltzmann solver turns cosmological parameters into a CMB power spectrum, but one run takes seconds of CPU time. An emulator is a fast stand-in that learns the answer from a set of runs and then returns the spectrum almost instantly. Survey analyses that call the solver millions of times depend on such stand-ins.

Many emulators are neural networks. A reduced-basis approach instead finds a small set of basis spectra that span the variation across parameter space, then fits the coefficients as smooth functions of the parameters. It is easier to check and to explain, but it can fail where the spectra change sharply, such as near the acoustic peaks, or when the prior is wide.

The problem asks for an emulator of this kind that reaches the accuracy surveys need across the full prior, and that gives an honest error estimate just outside it.

## Why it matters

Analysts running sampling chains on CMB data, and forecasters scanning many models, would use it on day one. Each chain step then costs a fraction of a millisecond instead of a solver run, so a full chain can run on one laptop in an afternoon.

## The benchmark

Status: **needed**.

Training data come from CLASS at full precision on ΛCDM parameter sets drawn from the prior before the code is frozen. The held-out set is a further 10⁴ parameter sets from the same prior, plus a second set drawn after freezing by the benchmark keepers, reaching 20% beyond the prior edges. The harness compares spectra with CLASS at the same settings and reports the maximum error over ℓ ≤ 2500. Evaluation time is measured on one laptop CPU core.

## What exists today

CLASS and CAMB are accurate but slow to call many times. Public emulators exist for CMB spectra, many of them neural networks trained on a modest number of runs. They are accurate inside their prior and tend to degrade outside it, and their error is often quoted as a typical value rather than as a worst case over the prior. A reduced-basis emulator with the same accuracy and an honest outside-prior error is not yet a standard tool.

## Where to start

Generate training spectra on a Latin hypercube over the prior, using CLASS at full precision. Compute principal components of the log spectra in blocks of ℓ, since the peaks need more basis vectors than the damping tail. Fit the coefficients with Gaussian processes or a low-order polynomial, and check the fit on held-out points. Build an error estimate from the residuals, and widen it near the prior edges.

## What counts

Meets the target if all three lines pass. Partial credit for the in-prior accuracy line met with a looser outside-prior error, or for speed met up to ℓ ≤ 1500 only.
