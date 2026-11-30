---
id: wind-clumping-inference-model
title: Clumped-wind inference model for hot-star mass loss
short: A method that recovers the true mass-loss rate of a hot star from spectra, even when its wind is lumpy.
field: astrophysics
tags:
- clumped-winds
- mass-loss
- stellar-winds
- spectral-inference
- radiative-transfer
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Mass-loss rates of hot stars could be inferred reliably from spectra, which removes a large systematic error from massive-star evolution models.
target:
- metric: Recovered mass-loss rate vs the input rate in synthetic clumped-wind spectra, held-out clump settings
  goal: within 30%
- metric: Clumping factor recovered from synthetic H-alpha and ultraviolet spectra, bias
  goal: ≤ 20%
- metric: Time for one inference, one 16-core CPU node
  goal: ≤ 1 h
compute: Each inference runs on a 16-core node for under an hour. A survey of a few hundred stars takes a few weeks of node time.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Winds of hot stars are not smooth. Dense clumps form in the outflow, and the emission from clumps differs from the emission from a smooth wind. Spectra fitted with smooth winds give mass-loss rates that are too high by a large factor, and this error propagates into evolution models. Correcting for clumping needs a radiative transfer model of the clumped wind, and a fit that recovers both the mass-loss rate and the clumping. Degeneracies between the two make the fit hard. The task is to build an inference method that uses clumped-wind spectra to recover the mass-loss rate and the clumping structure together, with honest uncertainties, for a range of hot-star winds.

## Why it matters

Evolution models of massive stars need their mass-loss rates. Mass loss decides whether a star keeps enough mass to explode as a supernova or to leave a black hole. A clumping-corrected rate removes a source of bias from these models.

## The benchmark

Status: **needed**.

The reference values are the input mass-loss rates and clumping settings used to generate the synthetic spectra, from a published clumped-wind radiative transfer code. Synthetic spectra are computed with a clumped-wind radiative transfer code for a set of mass-loss rates and clumping settings. The held-out set uses clumping settings not in the training range, set after the method is frozen. The harness reports the recovered mass-loss rate against the input, the clumping bias, and the time for one inference on a 16-core node.

## What exists today

Clumped-wind radiative transfer codes exist and are used to reanalyse hot stars. Fits typically assume a fixed clumping law and give mass-loss rates with large systematic uncertainties. Joint inference of the mass-loss rate and clumping across many spectral lines has been attempted for individual stars.

## Where to start

Begin with one hot star and a fixed clumping law. Generate synthetic H-alpha and ultraviolet spectra at several mass-loss rates and check that the fit recovers the input. Then let the clumping vary and measure the degeneracy between the two parameters. Add more spectral lines to break the degeneracy.

## What counts

Meeting the target means recovering the input mass-loss rate to within 30% and the clumping to within 20% on held-out spectra, in under an hour on a 16-core node. Partial credit goes to a method that recovers the mass-loss rate for a smooth wind only, or one that meets the target on a single star class.
