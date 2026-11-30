---
id: lensing-screened-modified-gravity-predictions
title: Weak-lensing predictions for screened modified-gravity models
short: A fast way to predict the weak lensing signal of galaxies and clusters in theories where the extra force is screened, checked against full ray tracing.
field: cosmology
tags:
- weak-lensing
- screening
- modified-gravity
- ray-tracing
- predictions
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Lensing surveys could test screened gravity against the signal from galaxy halos, with predictions that include the screening rather than assuming it away.
target:
- metric: Max relative difference in the convergence power spectrum for ℓ ≤ 1000 against a full ray-traced reference from simulations of screened gravity, over a held-out set of models
  goal: ≤ 2%
- metric: Wall time for one lensing prediction at a fixed set of ℓ values, one 64-core CPU node
  goal: ≤ 10 min
- metric: Halo-scale lensing profile, max relative difference against the full simulation for halos with mass 10¹² to 10¹⁵ solar masses
  goal: ≤ 5%
compute: Needs a set of full screened-gravity simulations with ray tracing as the reference, which is a cluster job, plus the fast model. A year or more for a strong team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Weak gravitational lensing measures how the shapes of distant galaxies are bent by the matter between them. The signal depends on the total mass, so it can test gravity. In screened modified gravity, the extra force is hidden inside dense halos and acts mainly in their outskirts, so the lensing signal is different from the standard prediction in a way that depends on the screening.

Predicting this signal needs simulations that include the screening, followed by ray tracing through the simulated volume. Such runs are expensive, and a cheap model must capture the halo profiles and the large-scale clustering at once.

The problem asks for a fast predictor for the convergence power spectrum and the halo lensing profile in screened models. It must match ray-traced simulations, and it should show where the screening makes the prediction differ from standard gravity.

## Why it matters

Lensing survey teams testing gravity would use it on day one. They could compare screened models with data on the scales where the screening acts, instead of relying on a fixed correction.

## The benchmark

Status: **needed**.

Reference predictions come from full simulations of screened gravity, with ray tracing through the simulated volume, for a set of models chosen before freezing. The held-out set is drawn by the benchmark keepers after freezing, with screening parameters outside the training set. The harness compares the convergence power spectrum and the halo profiles with the reference, and times one prediction on one 64-core CPU node.

## What exists today

Ray-traced simulations of screened gravity exist for a few models and are used to test fitting formulas. The formulas are fitted to those runs and are accurate in the range covered, but their error outside it is not well tested. Analytic halo-model predictions for screened lensing exist, but they miss parts of the screening transition. A general fast predictor with a checked error is not yet standard.

## Where to start

Start with the standard halo-model prediction for lensing, and identify the screening correction that changes the halo profiles. Fit that correction on a set of screened simulations, using the mass and the screening scale as inputs. Combine it with the large-scale clustering, and test the convergence spectrum against ray-traced runs. Widen the error band where the training set is sparse.

## What counts

Meets the target if all three lines pass on the held-out models. Partial credit for halo profiles accurate without the convergence spectrum, or for accuracy within one screening family only.
