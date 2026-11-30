---
id: shock-breakout-light-curve-model
title: Shock breakout light curve model for stellar explosions
short: A model of the first flash of light when a shock wave reaches the surface of an exploding star.
field: astrophysics
tags:
- shock-breakout
- light-curves
- supernovae
- radiation-hydrodynamics
- transients
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Early observations of supernovae could be used to measure the size and structure of the exploding star's outer layers, because the flash would be predicted accurately.
target:
- metric: Breakout duration and peak luminosity vs a full radiation-hydrodynamics reference, red supergiant and stripped progenitors
  goal: ≤ 20% error
- metric: Early light curve over the first two days, RMS magnitude difference vs the reference
  goal: ≤ 0.2 mag
- metric: Time for one light curve, one 32-core CPU node
  goal: ≤ 5 min
compute: A full reference calculation takes a cluster for days. The model runs in minutes on one CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a shock wave from an explosion reaches the surface of a star, it releases a brief, bright flash of light. The flash lasts from seconds to hours, depending on how big the star is and how its outer layers are arranged. Its brightness and colour reveal the outer structure, which is otherwise hidden. Modelling it needs radiation hydrodynamics in the optically thick and thin regimes, and the transition between them. Full calculations are slow and few, so models of the flash are often simplified in ways that have not been tested. The task is to build a breakout model that follows the shock and the radiation through the outer layers, reproduces full reference calculations for red supergiant and stripped progenitors, and runs fast enough for fits to early observations.

## Why it matters

Astronomers who catch supernovae within hours of explosion use the early light to measure the star's radius and outer layers. A tested model gives them fitting tools that do not rely on untested simplifications.

## The benchmark

Status: **needed**.

The reference is full radiation-hydrodynamics calculations of breakout for red supergiant and stripped progenitors at several radii and explosion energies. Test progenitors are chosen after the model is frozen and include a case not used to set the simplifications. The harness reports the breakout duration and peak luminosity errors, the early light curve error, and the time for one light curve on a 32-core node.

## What exists today

Analytic breakout models and simplified radiation-hydrodynamics codes are used to fit early light curves. They reproduce the duration well for red supergiants and less well for compact progenitors. Full calculations exist for a limited set of stars and energies, and the simplifications they are compared with have not been checked across that set.

## Where to start

Begin with a red supergiant envelope with a simple density profile and one explosion energy. Compare the breakout duration and peak luminosity with a full calculation. Add the progenitor structures and the energies. Then add the second class of progenitor.

## What counts

Meeting the target means matching breakout duration and peak luminosity to 20% and the early light curve to 0.2 magnitudes, with one light curve in five minutes on a 32-core node. Partial credit goes to a model that meets the target for red supergiants alone.
