---
id: fast-tensor-b-mode-transfer
title: Fast tensor-mode transfer functions for B-mode forecasts
short: A way to compute the imprint of primordial gravitational waves on the CMB quickly and accurately, for many strengths of the signal at once.
field: cosmology
tags:
- tensor-modes
- b-modes
- cmb
- gravitational-waves
- boltzmann
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Forecasts for future CMB polarization experiments could scan many signal strengths and survey designs in the time a single run takes now.
target:
- metric: Max relative difference in the primordial B-mode spectrum C_ℓ^BB for 2 ≤ ℓ ≤ 300 against a full tensor Boltzmann reference, ΛCDM plus tensor models with r from 0 to 0.1
  goal: ≤ 0.5%
- metric: Time to produce tensor spectra for a grid of 20 values of r, as a fraction of the full reference, one 64-core CPU node
  goal: ≤ 0.1
- metric: Reionization bump of C_ℓ^BB for 2 ≤ ℓ ≤ 20 with the reionization history varied, max relative difference against the reference
  goal: ≤ 2%
compute: CPU work with the reference Boltzmann code. A few months of engineering.
starting_points:
- name: CLASS
  url: https://github.com/lesgourg/class_public
  note: Computes the full tensor transfer function and B-mode spectrum as a reference.
- name: CAMB
  url: https://github.com/cmbant/CAMB
  note: A second reference for tensor and polarization outputs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Inflation, the very fast expansion of the early universe, may have produced gravitational waves. These waves leave a faint twisting pattern, called B-modes, in the polarization of the CMB. The strength of the pattern is set by a number called r. Searching for B-modes is among the most demanding measurements in cosmology.

Predicting the B-mode spectrum for a given r means following tensor perturbations through the universe, then through reionization and gravitational lensing, which mixes some signal into B-modes. Forecasts and data analyses need this prediction for many values of r and many cosmologies, so the cost adds up.

The problem asks for a method that computes the primordial tensor transfer function, and the B-mode spectrum built on it, quickly for a whole grid of r values, to the accuracy of a full solver. The expensive transfer function should be reused across r, which enters as an overall scale on the primordial part.

## Why it matters

Teams designing future CMB polarization experiments would use it on day one to compute forecasts for many values of r and many instrument designs. Analysts checking data for primordial B-modes need the same predictions for each fit.

## The benchmark

Status: **needed**.

Reference spectra come from a full tensor Boltzmann calculation in CLASS or CAMB, for ΛCDM with tensor amplitudes from r = 0 to 0.1, with models drawn before freezing. The held-out set is chosen by the benchmark keepers after freezing, with reionization optical depths and tensor tilts outside the training set. The harness compares the primordial B-mode spectrum and the reionization bump with the reference, and times the grid on one 64-core CPU node.

## What exists today

CLASS and CAMB compute the tensor transfer function and the B-mode spectrum as part of the full calculation, so each cosmology needs its own tensor run. Forecasting codes often use interpolation tables for common models. These are fast but are built for fixed cosmologies, and their accuracy away from those choices is not formally checked.

## Where to start

Start by separating the tensor transfer function from the amplitude r, and check that the spectrum is linear in r at fixed cosmology. Build a table of transfer functions over the cosmological parameters that matter, and interpolate in log ℓ on a sampling set taken from the reference. Treat the reionization bump with a separate high-accuracy pass. Compare the table against full runs at several random cosmologies.

## What counts

Meets the target if all three lines pass. Partial credit for accurate primordial B-modes without the reionization bump, or for an accurate table within one fixed cosmology family only.
