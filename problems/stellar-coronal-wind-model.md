---
id: stellar-coronal-wind-model
title: Coronal and wind model for Sun-like stars from magnetograms
short: A model that turns a star's surface magnetic map into an estimate of the wind and gas it loses.
field: astrophysics
tags:
- stellar-corona
- stellar-wind
- magnetograms
- space-weather
- mhd
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Stellar wind environments of planet-hosting stars could be estimated from magnetic maps, which feeds habitability and atmospheric escape studies.
target:
- metric: Solar wind velocity at 1 AU from the solar magnetogram, vs in situ measurements, RMS error
  goal: ≤ 50 km/s
- metric: Mass-loss rate of a Sun-like star vs estimates from astrospheric measurements, within a factor
  goal: within a factor of 3
- metric: Time for one model, one 32-core CPU node
  goal: ≤ 1 h
compute: One model takes a node for under an hour. Surveys of a few hundred stars take a week.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A star's corona is shaped by its magnetic field, and the field lines open up into a wind that carries mass and angular momentum away. The structure depends on where the field is strong and where it is weak. For the Sun, simple models built from its magnetic maps reproduce the wind speed at Earth with moderate skill. For other stars, magnetic maps exist for only a few, and their coronal and wind properties are inferred from indirect measurements. The task is to build a coronal and wind model that takes a stellar magnetogram, produces the open field and wind speed, and reproduces solar wind measurements. Then it should be applied to stars with reliable magnetic and wind constraints.

## Why it matters

Teams studying planetary atmospheres around other stars need the wind pressure and mass loss to estimate how much atmosphere a planet keeps. A model that matches the Sun gives them a reference to test against.

## The benchmark

Status: **needed**.

Solar magnetograms and in situ solar wind measurements at 1 AU from spacecraft form the reference for the Sun. The stellar test set is a small group of Sun-like stars with magnetograms and wind estimates from astrospheric observations, chosen after the model is frozen. The harness reports solar wind speed errors, the stellar mass-loss ratios, and the time for one model on a 32-core node.

## What exists today

Potential field and simple magnetohydrodynamic coronal models are used for the Sun and for some Sun-like stars. They reproduce the large-scale wind structure, but the wind speed at Earth carries errors of tens of kilometres per second. Stellar applications are limited by the small number of magnetograms with good coverage.

## Where to start

Begin with a potential field extrapolation of a solar magnetogram and a simple speed law. Compare the resulting wind speed at 1 AU with the spacecraft data over one solar rotation. Add a simple magnetohydrodynamic step and check the improvement. Apply the same model to a stellar magnetogram once the solar test passes.

## What counts

Meeting the target means a solar wind speed error of 50 km/s or less and a stellar mass-loss estimate within a factor of 3, in under an hour on one 32-core node. Partial credit goes to a model that matches the solar wind speed alone.
