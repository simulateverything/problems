---
id: 21cm-power-spectrum-emulator
title: Emulator for the 21-cm power spectrum across reionization
short: A fast stand-in for the 21-cm power spectrum as a function of scale and redshift, learned from a set of full simulations.
field: cosmology
tags:
- 21-cm
- emulator
- reionization
- power-spectrum
- surrogate
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Radio experiments could fit the 21-cm signal with models that include reionization physics, in the same time they now spend on simple models.
target:
- metric: Max relative error of the 21-cm power spectrum for 0.05 ≤ k ≤ 1 Mpc⁻¹ and redshifts 6 to 20, against full simulations, held-out models inside the prior
  goal: ≤ 5%
- metric: Evaluation time for the power spectrum at 20 redshifts, one laptop CPU core
  goal: ≤ 10 ms
- metric: Max relative error for model parameters 20% beyond the prior, against full simulations, same k and redshift range
  goal: ≤ 15%
compute: CPU or GPU cluster time for a training set of full simulations. A few months of work for a strong team.
starting_points:
- name: 21cmFAST
  url: https://github.com/21cmfast/21cmFAST
  note: Generates the 21-cm simulations that the emulator is trained on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The 21-cm line of neutral hydrogen is expected to show the epoch of reionization as a faint radio signal. Its power spectrum, which measures how the signal varies from place to place on the sky and in frequency, depends on the source properties and on how the gas was heated and ionized.

Computing this spectrum for a model needs a simulation of the volume, which is costly. Radio experiments need to test many models against noisy data, so a fast predictor is essential.

The problem asks for an emulator of the 21-cm power spectrum over a range of scales and redshifts. It must match full simulations to a stated accuracy across the prior, and it should say how far it can be trusted outside the prior.

## Why it matters

Teams analysing 21-cm data from radio telescopes would use it on day one. They can fit models of the source population directly, instead of simulating each point.

## The benchmark

Status: **needed**.

Training data come from full 21-cm simulations with a design of source parameters fixed before freezing. A held-out set of parameter sets is drawn from the prior, and a second set is drawn by the benchmark keepers after freezing, reaching 20% beyond the prior. The harness compares the power spectrum for 0.05 ≤ k ≤ 1 Mpc⁻¹ over redshifts 6 to 20, and times the evaluation on one laptop CPU core.

## What exists today

Emulators for the 21-cm power spectrum exist, many built on semi-numerical simulations and some on neural networks. They are accurate inside their training range for the models they were built for. Their error outside the prior, and for source models other than the training family, is less often tested. A general emulator with a tested error over the full prior is not yet standard.

## Where to start

Generate a Latin hypercube of source parameters, and compute the 21-cm power spectrum for each. Fit the log power as a smooth function of k, redshift and parameters with a neural network or Gaussian process. Check on held-out parameter sets, and then at the edges of the prior. Build an error band from the residuals.

## What counts

Meets the target if all three lines pass on the held-out parameter sets. Partial credit for the in-prior accuracy met over part of the redshift range, or for the speed line met with a looser in-prior error.
