---
id: fast-feedback-gas-fraction-emulator
title: An emulator for hot gas fractions across feedback settings
short: A fast surrogate that predicts how much gas stays in halos for a range of black hole feedback settings, trained on a set of full simulations.
field: cosmology
tags:
- emulator
- gas-fraction
- agn-feedback
- machine-learning
- surrogate
difficulty: 63
benchmark: needed
status: open
reviewed: false
unlocks: Analyses of feedback could sweep many settings in seconds, which would let surveys fit feedback alongside cosmology.
target:
- metric: Gas fraction in halos above 10¹³ solar masses vs full simulation results at held-out feedback settings, measured on one H100 GPU
  goal: ≤ 3%
- metric: Matter power spectrum suppression at k between 1 and 10 (h/Mpc) vs full simulation results at held-out feedback settings
  goal: ≤ 1%
- metric: Time to predict one set of statistics for one feedback setting, one 64-core CPU node
  goal: ≤ 1 s
compute: A GPU cluster for the training set of full runs. The emulator itself runs on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Feedback from black holes changes the matter distribution on small scales. It reduces the gas in massive halos and makes the power spectrum weaker at high wavenumbers. A survey that wants to fit cosmology needs to know how strongly feedback acts, and that means running full simulations at many feedback settings.

An emulator trained on those runs can predict the statistics for any setting. The risk is that it fails for settings it has not seen, or that its errors are larger than the errors in the survey. Training data must cover the feedback range, and the error must be measured on held-out settings.

The ask: an emulator for gas fractions and power spectrum suppression across feedback settings, with errors on held-out settings below the set tolerances, and a prediction time of about a second on a CPU node.

## Why it matters

Survey analyses need to know how much feedback can change the matter power spectrum. On day one, a team would use the emulator to sweep feedback settings for an analysis and see which ones the data can reject.

## The benchmark

Status: **needed**.

Training data comes from full simulations with seeds fixed before the emulator is built. Observed gas fractions come from published, measured cluster data. The held-out feedback settings and the fresh seeds are chosen after the emulator is frozen. The harness reports the gas fraction error in halos above 10¹³ solar masses, the power spectrum suppression error, and the prediction time on one 64-core CPU node.

## What exists today

Emulators for matter power spectra with cosmology inputs exist and are used widely. Feedback-dependent emulators have been built for a few statistics, and they are tested on a limited set of settings. Errors at held-out settings are reported in some studies, and the error budget for surveys is not always stated. Full simulations for training are costly, so most emulators rely on a small number of runs.

## Where to start

Collect a set of full simulations that vary the feedback settings, and split them into training and held-out sets. Train a simple emulator for the gas fraction in one mass bin, and check its errors on the held-out sets. Add the power spectrum suppression, and find where the emulator is least accurate. Add training runs in that region, then test on fresh seeds. Report the prediction time on one CPU node.

## What counts

A solution meets the target when the gas fraction, power spectrum and prediction time lines are all met. Partial credit goes to an emulator that meets the gas fraction line for one mass bin, or one that meets the power spectrum line over a narrower range of settings.
