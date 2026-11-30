---
id: reduced-srs-sbs-instability-model
title: Laser-plasma instability model that matches experiments
short: A reduced model of the plasma instabilities that scatter laser light in fusion targets, checked against measured scattering in experiments.
field: plasma
tags:
- laser-plasma instabilities
- stimulated raman scattering
- stimulated brillouin scattering
- laser fusion
- reduced model
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Laser energy coupling could be predicted for each shot, so designs stop depending on trial and error at high laser intensity.
target:
- metric: Reflected light fraction from stimulated Raman and Brillouin scattering vs measured values on published experiments
  goal: Within 20% of measured
- metric: Growth-rate predictions vs full kinetic reference on held-out plasma profiles
  goal: Within a factor of 1.5
- metric: Wall time for one target-scale profile, one 32-core CPU node
  goal: ≤ 5 min
compute: Full kinetic reference runs for one profile take hours to days on a large node. The reduced model should give answers in minutes, and calibration needs a database of reference cases.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When an intense laser enters a plasma, it can excite waves in the plasma that scatter the light back out. Stimulated Raman and Brillouin scattering are the two main cases. Scattering wastes laser energy, and it can send energy in the wrong direction, both of which damage the implosion.

The instabilities depend on plasma density, temperature, flow and laser intensity, and they can grow very fast. Kinetic simulations capture them well, but they are too costly to run for every shot. Designers rely on reduced models calibrated to experiments, and these can fail when the plasma moves or the intensity changes.

This problem asks for a reduced model of stimulated scattering that predicts the reflected light for a plasma profile. It must match measured scattering on published experiments and match kinetic growth rates on held-out profiles, and it must run in minutes.

## Why it matters

Laser fusion teams use scattering predictions to choose laser intensity and wavelength for each campaign. On day one, a team would run the model on the planned target profiles and reject plans where the predicted scatter exceeds the energy budget.

## The benchmark

Status: **needed**.

Reference data are measured scattering fractions from published experiments, and growth rates from kinetic simulations on a public set of plasma profiles. A held-out set of profiles is generated with a fixed seed after the model is frozen, and each is checked against a kinetic reference. Measured data are used only as a final test, and never for fitting.

The harness reports scatter error, growth-rate error and wall time on one 32-core CPU node.

## What exists today

Kinetic and reduced models of stimulated scattering are used in several laboratories, and reduced models are calibrated to specific campaigns. They can match one set of experiments well and drift when the conditions change. Honest status: the instabilities are known, but a reduced model that holds across many campaigns with a known error bound is not yet shared.

## Where to start

Start from the linear growth-rate formulas for Raman and Brillouin scattering in a uniform plasma, then add gradients and flow along the beam path. Build a training set of kinetic growth rates on profiles from a public set. Fit a reduced model with a physically based form, not a black box, and test on held-out profiles. Report which profile features cause the largest error.

## What counts

A model that meets the scatter and growth-rate targets on held-out profiles and runs in five minutes on one CPU node meets the goal. Partial credit goes to a model that matches the growth rates on held-out profiles but not the measured scatter, or that matches published campaigns only for one laser wavelength.
