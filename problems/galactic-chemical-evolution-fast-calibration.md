---
id: galactic-chemical-evolution-fast-calibration
title: Galactic chemical evolution model fast enough for full Bayesian calibration
short: A quick model of how the elements build up in a galaxy over time, fast enough to fit its many settings to observed stars in one run.
field: astrophysics
tags:
- galactic chemical evolution
- bayesian calibration
- elements
- stellar abundances
- galaxies
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Galactic chemists could fit all their input choices together, including the yields of each site, and report honest intervals on the element histories of the Milky Way.
target:
- metric: Fit quality to observed stellar abundances of a held-out set of elements, reduced χ²
  goal: ≤ 2
- metric: Coverage of withheld abundance trends by the 68 % posterior predictive intervals, fraction inside
  goal: ≥ 60 %
- metric: Wall time for one model evaluation over a 13 Gyr history, one CPU core
  goal: ≤ 0.1 s
compute: A full calibration needs about a million model evaluations, which is a CPU job of a day or two on one node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The elements in stars were built up over the history of a galaxy. Each generation of stars returns some of its material through winds and explosions. The amount of each element returned depends on the stars that made it. Galactic chemical evolution models track this build-up over time, and they are used to read the history of the Milky Way from its stars.

These models have many settings, including the rates of star formation and gas inflow, and the yields of each type of site. They are often fitted by hand, which makes the results hard to reproduce, and fits that do explore the settings are too slow to be checked thoroughly.

The problem asks for a fast model that can be fitted with full Bayesian calibration. It must reproduce observed abundance trends, and it must report intervals that hold on withheld trends.

## Why it matters

Galactic archaeologists use these models to date when elements formed and to link stellar populations to their birthplaces. A calibrated model lets them compare site yields directly with the observed history.

## The benchmark

Status: **needed**.

Reference data are measured abundances of stars in the Milky Way from published surveys and compilations. A held-out set of elements and trends, kept by the benchmark keepers, is never used in calibration. The harness reports the fit quality on the fitted elements and the coverage on the withheld trends, and times one model evaluation on the stated CPU core.

## What exists today

Many galactic chemical evolution models exist, from simple one-zone models to detailed models with spatial structure. Simple models are fast and are often fitted by hand. Detailed models capture more physics but are slow, so their parameter spaces are rarely explored fully. Few studies report calibrated uncertainties that have been checked on withheld data.

## Where to start

Write a one-zone model with star formation, gas inflow and outflow, and a yield table for each site. Calibrate the settings on a subset of elements using a sampler that handles many parameters. Check the fit on the remaining elements and measure the coverage of predicted trends. Report which settings the data constrain and which they do not. Publish the model, the calibration and the data used.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a calibrated model that meets the fit line for iron-peak elements, and to a documented list of unconstrained settings.
