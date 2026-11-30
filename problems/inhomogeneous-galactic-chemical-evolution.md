---
id: inhomogeneous-galactic-chemical-evolution
title: Galactic chemical evolution with inhomogeneous mixing in simulated galaxies
short: A model that tracks how unevenly the elements from explosions spread through a galaxy's gas, and how that unevenness shows up in its stars.
field: astrophysics
tags:
- galactic chemical evolution
- mixing
- galaxy simulations
- stellar abundances
- scatter
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Models of element build-up could explain why stars born at the same time show different abundances, and could predict the spread for each element and each galaxy type.
target:
- metric: Spread in iron abundance of stars at fixed age versus observed spreads in a held-out set of stellar populations, mean absolute error in dex
  goal: ≤ 0.1 dex
- metric: Mean abundance trend of α-elements versus observed trend in the same populations, mean absolute error in dex
  goal: ≤ 0.1 dex
- metric: Wall time for one galaxy-scale model to 13 Gyr, one 64-core CPU node
  goal: ≤ 72 hours
compute: Each galaxy-scale model needs days on a CPU cluster. A calibrated set of models for a study needs several weeks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Chemical evolution models often assume that the gas in a galaxy is mixed evenly. In reality, each explosion enriches a small region, and the enriched gas mixes only slowly. Stars born in different places therefore carry different abundances, even if they formed at the same time.

This spread is seen in observed stars and carries information about the explosion rates and the mixing. Simulations of galaxies can model it, but they are costly and their subgrid treatment of mixing is uncertain. Simple models that assume even mixing cannot reproduce the spread.

The problem asks for a model of inhomogeneous chemical evolution, calibrated against galaxy simulations and observed stellar populations. It must reproduce the spread at fixed age and the average abundance trends, and it must be checked on populations it was not calibrated on.

## Why it matters

Galactic archaeologists use the spread in stellar abundances to date stars and to trace their birthplaces. A model that predicts the spread helps them separate true variations from measurement error.

## The benchmark

Status: **needed**.

Reference data are abundances of stars from published spectroscopic surveys, grouped by age and location. Galaxy-simulation reference runs come from public codes. The benchmark keepers hold back a set of stellar populations, chosen after the model is frozen, that are not used in calibration. The harness reports the spread and trend errors on that set and times one model run on the stated CPU node.

## What exists today

Models with inhomogeneous mixing reproduce the broad spread in observed stars, but the amount depends on the mixing prescription, which is not well constrained. Galaxy simulations with resolved mixing are few and expensive. Comparisons across models often use different populations and definitions of spread, which makes results hard to compare.

## Where to start

Define a subgrid model for how each explosion enriches its neighbourhood and how the enriched gas mixes. Calibrate the mixing on a few galaxy simulations, and then on a subset of observed populations. Check the spread and the trend on the held-back populations. Report which mixing settings the data constrain. Publish the model, the calibration and the comparison.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a model that meets the spread line for one element, and to a documented list of mixing settings that the data constrain.
