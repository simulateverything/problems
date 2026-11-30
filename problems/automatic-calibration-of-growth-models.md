---
id: automatic-calibration-of-growth-models
title: Automatic calibration of growth models to in situ data
short: A pipeline that tunes the rate settings of a film growth model until its predictions match measured growth curves, without hand tuning.
field: materials
tags:
- calibration
- thin-films
- inverse-problems
- growth-models
- optimisation
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: A lab could load its own growth curves and get a calibrated model for a new material in one working day, instead of weeks of manual fitting.
target:
- metric: Normalised RMS error on 20 published growth curves not used in tuning, same material family
  goal: ≤ 0.1
- metric: Wall time for a full calibration of one material, one H100 GPU
  goal: ≤ 12 hours
- metric: Fraction of rate parameters with a single consistent fit across 10 random restarts
  goal: ≥ 80 %
compute: A few GPU-days per material for a full fit, or less if the search uses a good prior. Results should be reproducible from the same seeds.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A film growth model has many rate settings, such as diffusion barriers, sticking probabilities and deposition rates. Most are not measured directly. Researchers usually tune them by hand until a growth curve looks right, and the result often fits one curve but fails on another.

A calibration pipeline would take the model and a set of measured curves, and search the rate space in a way that is systematic and checkable. It should report which settings are well determined and which are not, so that a user knows what the model can and cannot say.

The ask is a general pipeline that works with any rate-based growth model, that fits a material from its growth data, and that tests itself on curves held out from the fit. It must show the uncertainty of the fitted values.

## Why it matters

Teams that run thin film growth experiments would use it on day one. They would feed in their curves, run the fit, and use the calibrated model to choose the next experiment, which saves many lab runs.

## The benchmark

Status: **needed**.

Reference data are published in situ growth curves for several metals, plus synthetic curves from a known set of rates, which test whether the pipeline recovers the true values. The benchmark keepers hold back 20 curves from a material family, which the pipeline never sees during fitting.

The harness reports the held-out error, the run time on one H100 GPU, and the restart consistency.

## What exists today

Standard optimisation and Bayesian fitting tools can fit a model to data, but they are not tailored to kinetic growth models, which are expensive and noisy. Most published work fits a few parameters by hand for one material. No open pipeline is known to me that covers general rate models and reports which parameters are not determined.

## Where to start

Start with synthetic data from a known rate set, and check that the pipeline recovers those rates. Use an ensemble of optimisers with different seeds, and record every fit. Add a profile-likelihood or similar check to see which parameters the data constrain. Once the synthetic test passes, apply the pipeline to one published material and hold back half the curves for testing.

## What counts

Meeting the target needs the held-out error, the run time and the restart consistency together. Partial results are a pipeline that recovers known rates on synthetic data, and a fit that passes the held-out test on one material.
