---
id: agb-dust-driven-wind-model
title: Dust-driven wind model for evolved cool giants
short: A model of how dust forms in the outflow of old, cool giant stars and pushes the gas away.
field: astrophysics
tags:
- dust-driven-winds
- agb-stars
- mass-loss
- dust-formation
- cool-giants
difficulty: 65
benchmark: needed
status: open
reviewed: false
unlocks: Models of the gas and dust that old giant stars return to galaxies could predict their output from first principles, which feeds chemical evolution models.
target:
- metric: Mass-loss rate vs measured rates from CO and infrared observations of Galactic AGB stars
  goal: within a factor of 2
- metric: Wind velocity vs observed outflow velocities of the same stars, relative error
  goal: ≤ 20%
- metric: Wall time for one wind solution, one CPU core
  goal: ≤ 1 h
compute: One coupled dynamic model takes a CPU core for one to several hours. A grid of a few hundred models takes a cluster for a week.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Old giant stars on the asymptotic giant branch lose most of their mass in a slow, dusty wind. Pulsations lift gas high into a cool atmosphere, where molecules and dust grains form. Radiation pressure on the grains then drags the gas outward. Coupling the pulsation, the chemistry of dust formation, and the radiation force is hard, because each depends on the others in a short time. Simple wind formulas skip most of this. The task is to build a model that couples pulsation, grain nucleation and growth, and radiative driving, and reproduces the measured mass-loss rates and wind speeds of nearby giants. The model must be fast enough to run for a whole grid of stellar parameters.

## Why it matters

Chemical evolution models of galaxies and models of dust in the early universe depend on how much dust and gas these stars return. A calibrated wind model makes that return predictable from stellar properties.

## The benchmark

Status: **needed**.

Reference data are mass-loss rates and outflow speeds of Galactic asymptotic giant branch stars from published CO and infrared observations, with distances and luminosities from parallax. The calibration uses a subset of these stars, and the test uses the rest, chosen after the model is frozen. The harness reports the mass-loss ratio and speed error against the observations, and the wall time of one solution on one CPU core.

## What exists today

Dynamic models of dust-driven winds couple pulsation and dust formation for a limited set of stellar parameters. They can reproduce the mass-loss rates of some giants, but results depend on the assumed grain properties and on pulsation strength. Most population models use simple prescriptions. A coupled model that matches a range of observed giants has not been established.

## Where to start

Begin with one Mira-like star. Use a simple pulsation model to drive the outer layers and a single grain species to find the dust formation and the radiative push. Compare the resulting mass-loss rate and speed with the observations of that star. Add grain species, the chemistry, and then more stars.

## What counts

Meeting the target means matching observed mass-loss rates to within a factor of 2 and wind speeds to 20%, in an hour on one CPU core. Partial credit goes to a model that matches the speeds alone, or one that works for oxygen-rich giants only.
