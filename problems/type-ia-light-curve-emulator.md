---
id: type-ia-light-curve-emulator
title: Emulator for Type Ia supernova light curves
short: A fast stand-in for slow radiative transfer calculations that predicts how bright a Type Ia explosion looks over time.
field: astrophysics
tags:
- type-ia-supernova
- light-curves
- emulator
- radiative-transfer
- surrogate-model
difficulty: 24
benchmark: needed
status: open
reviewed: false
unlocks: Cosmology and survey teams could fit Type Ia light curves to explosion models in seconds, which makes model choices testable against large samples.
target:
- metric: Peak B-band magnitude vs full radiative transfer, held-out explosion models
  goal: ≤ 0.05 mag
- metric: Light curve shape over sixty days, RMS magnitude difference vs full radiative transfer
  goal: ≤ 0.05 mag
- metric: Time to produce one light curve, one laptop CPU
  goal: ≤ 0.1 s
compute: Training data come from a cluster running radiative transfer for a few weeks. Training uses one GPU for a day. Prediction runs on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A Type Ia supernova is seen through the light from its expanding debris, which heats up and cools as it thins. Predicting the light curve from an explosion model needs radiative transfer through the ejecta at many times and wavelengths, and each calculation takes hours. Surveys and cosmology teams want to compare models with thousands of observed explosions, so this cost is too high. An emulator can learn the map from a model's ejecta structure and composition to its light curve, using a set of full calculations. The emulator has to match the full calculation to within the observational noise and report where it is unreliable.

## Why it matters

Measurements of cosmic expansion rely on the brightness of Type Ia supernovae. A fast light curve model lets cosmology teams test explosion physics against survey data without changing their distance pipeline each time.

## The benchmark

Status: **needed**.

The reference values are full radiative transfer light curves for each training model, computed with the same ejecta. Training light curves come from full radiative transfer calculations for a set of explosion models with varied ejecta mass, composition and velocity. Held-out models, chosen after the emulator is frozen, include some outside the training range. The harness reports peak magnitude error, light curve shape error over 60 days, and the time for one light curve on one laptop CPU.

## What exists today

Radiative transfer codes for Type Ia light curves are accurate and widely used, but each model takes hours. Several groups have fitted simple parametric light curve models, which work well for typical explosions and poorly for unusual ones. Emulators for these light curves have been tested mainly within their training sets.

## Where to start

Begin with a single family of explosion models and a small set of full light curves. Fit the peak magnitude against the ejecta mass and velocity with a simple regression. Then predict the full light curve using a basis of shapes. Check the residuals on held-out models before expanding the parameter range.

## What counts

Meeting the target means peak magnitudes within 0.05 magnitudes on held-out models, and light curve shapes within 0.05 magnitudes, with one light curve in a tenth of a second on a laptop CPU. Partial credit goes to an emulator that meets the peak target alone.
