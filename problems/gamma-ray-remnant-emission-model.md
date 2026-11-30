---
id: gamma-ray-remnant-emission-model
title: Gamma-ray emission model for supernova remnants
short: A model that predicts the gamma-ray light from remnants, and tells apart light from accelerated protons and from electrons.
field: astrophysics
tags:
- gamma-rays
- supernova-remnants
- cosmic-rays
- emission-model
- fermi
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Gamma-ray observations could be used to decide whether remnants accelerate protons, which is the main question about the origin of cosmic rays.
target:
- metric: Gamma-ray flux spectrum vs a published reference calculation for a set of remnants, 0.1–100 GeV, relative error
  goal: ≤ 10%
- metric: Fraction of hadronic vs leptonic flux recovered on mock observations with known inputs, bias
  goal: ≤ 15%
- metric: Time to compute one remnant's spectrum, one laptop CPU
  goal: ≤ 10 s
compute: Laptop-scale work per remnant. Fitting a sample of several dozen remnants takes a few CPU-days.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Accelerated particles make gamma rays when they collide with gas or scatter off light and magnetic fields. Protons hitting gas make neutral pions, which decay to gamma rays. Electrons scatter light and produce gamma rays by a different route. The two routes give different spectral shapes, and telling them apart is the key test of whether remnants accelerate protons. The gas density, the particle spectrum, and the radiation field all enter the calculation. The task is to build an emission model that computes both contributions for a remnant from its inputs, reproduces published reference spectra, and shows how well the two can be separated when the inputs are uncertain.

## Why it matters

Gamma-ray astronomers fit remnant spectra to decide whether they produce cosmic rays. A model that separates the two routes, with its uncertainty, sets how much a remnant's spectrum can tell them.

## The benchmark

Status: **needed**.

The reference is published gamma-ray spectra of a set of well-observed remnants, with their inputs, and reference calculations for the same inputs. Mock observations with known inputs test the separation, and they are generated after the model is frozen. The harness reports the spectral error against the reference, the bias in the hadronic fraction on mock data, and the time for one remnant on one laptop CPU.

## What exists today

Hadronic and leptonic models of remnant emission are used in published fits, and they can reproduce the spectra of individual remnants. Degeneracies between the two routes are known, and results depend on the gas density and the radiation field. Few models report the separation power across a set of remnants.

## Where to start

Begin with the pion-decay spectrum for one remnant, with a known gas density and particle index. Compare with a published reference spectrum. Add the inverse-Compton term and check the total. Then build the mock observations and measure how well the hadronic fraction is recovered.

## What counts

Meeting the target means matching reference spectra to within 10%, recovering the hadronic fraction on mock data within 15%, with one spectrum in ten seconds on a laptop CPU. Partial credit goes to a model that meets the spectral target for one remnant.
