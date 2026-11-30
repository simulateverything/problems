---
id: physical-aging-of-glass-in-hours
title: Simulation of glass physical aging over long times
short: A computer model that predicts how a glass slowly changes its structure and density over months or years, using a much shorter simulation.
field: materials
tags:
- physical-aging
- glass
- long-timescale
- surrogate-model
- relaxation
difficulty: 82
benchmark: needed
status: open
reviewed: false
unlocks: Glass makers could predict whether a glass part will change shape or density over its service life, without waiting years for a test.
target:
- metric: Enthalpy or density change during aging, against measured aging data for a held-out glass over the measured time range
  goal: Error ≤ 10 % of the total change
- metric: Extrapolation of the density change to ten years, against measured long-term data where available
  goal: Error ≤ 20 % of the total change
- metric: Wall time to simulate a 1000-atom glass over a time equivalent to one year of aging, one H100 GPU
  goal: ≤ 72 hours
compute: A GPU cluster for the accelerated runs and the training data. Once a model is trained, its predictions are cheap.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

After a glass is cooled, its structure keeps relaxing slowly towards the liquid's equilibrium. This physical aging changes its density, its stiffness and its energy, and over years the changes can matter for lenses, seals and bulk glass parts. The time scales are far beyond any simulation, and measured aging data cover only a few months for most glasses.

A model that describes the aging kinetics could bridge the gap. It would be trained on short simulations, and extrapolate to long times with a rule whose limits are checked against the measured data. The risk is an extrapolation that looks right over the measured range and fails beyond it.

The ask is a method that predicts the density or enthalpy change of a glass over years, trained on accessible simulation and measured data, and checked on a held-out glass over the measured range and against long-term data.

## Why it matters

Makers of optical glass, sealed glass components and glass containers would use it on day one. They would set a cooling history and a service temperature, read the expected change over years, and check whether their tolerances still hold.

## The benchmark

Status: **needed**.

Reference data are measured aging curves of glasses from published long-term studies, and simulation data from accelerated runs on small systems, with the thermal history recorded. The benchmark keepers hold back a held-out glass and its aging data, which is not released, and test the extrapolation on that glass. The harness reports the error over the measured range and the extrapolation error, and times the simulation on one H100 GPU.

## What exists today

Phenomenological models of structural relaxation, such as those based on a distribution of relaxation times, describe aging curves for many glasses. They are fitted to each glass, and extrapolations are sensitive to the fit. Molecular simulations reach only short aging times. No open method is known to me that is tested on a held-out glass with long-term data.

## Where to start

Begin with a phenomenological relaxation model fitted to one glass with measured aging data, and check the fit over the measured range. Use short simulations to set the parameters of the model for a second glass. Check the extrapolation on the second glass against its measured data. Report the extrapolation error separately from the fit error.

## What counts

Meeting the target needs the aging error, the extrapolation error and the wall time together. Partial results are a fit that describes measured aging over the measured range for one glass, and a simulation that matches a short aging curve for a small system.
