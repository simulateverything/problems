---
id: stellar-flare-rate-emulator
title: Emulator for stellar flare rates from activity indicators
short: A learned model that predicts how often a Sun-like star flares, from its brightness and activity signals.
field: astrophysics
tags:
- stellar-flares
- stellar-activity
- emulator
- time-series
- machine-learning
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Planet habitability studies could estimate flare exposure for stars that have only a few observations, without a full monitoring campaign.
target:
- metric: Flare rate per day for held-out stars vs observed rates from space photometry, log error
  goal: ≤ 0.3 dex
- metric: Flare energy distribution slope vs observed distribution, held-out stars
  goal: within 0.1
- metric: Time for one star's prediction, one laptop CPU
  goal: ≤ 1 s
compute: Training uses public photometric time series and takes a GPU for a day. Prediction runs on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Sun-like stars and cooler dwarfs produce flares, sudden bursts of light that come from magnetic energy being released. Space telescopes have measured flares on thousands of stars, and the rate of flares depends on how active a star is. Predicting the rate for a star without long monitoring would help studies of planets around these stars, because flares can damage atmospheres and sterilise surfaces. The task is to build an emulator that takes simple activity indicators, such as rotation period, brightness variations and chromospheric activity, and predicts the rate and energy distribution of flares. The emulator must give an honest range for its prediction, because flaring varies from star to star.

## Why it matters

Exoplanet teams planning atmospheric studies need to know how much flaring a host star produces. A trained emulator gives them an estimate and a range for stars that have only a few observations.

## The benchmark

Status: **needed**.

Training uses published flare catalogues from public space photometry of nearby Sun-like and cool stars. Held-out stars are selected by catalogue sample, not at random, and are fixed before the emulator is trained. The harness reports the log error in flare rate, the slope of the flare energy distribution, and the time per prediction on one laptop CPU.

## What exists today

Flare rates have been measured for thousands of stars, and empirical relations link flare rate to rotation and activity. These relations reproduce the overall trend but have large scatter for individual stars. Few emulators have been tested on held-out catalogues with calibrated ranges.

## Where to start

Begin with a single flare catalogue for one stellar class. Fit a simple model of flare rate against rotation period and photometric variability, and check its residuals on held-out stars. Add the energy distribution and an uncertainty range. Extend to other stellar classes only after the single class passes.

## What counts

Meeting the target means predicting flare rates to within 0.3 dex on held-out stars and matching the energy slope to 0.1, with a prediction in one second on a laptop CPU. Partial credit goes to a rate prediction without the energy slope, or one that works only for Sun-like stars.
