---
id: rotating-binary-evolution-model
title: Binary evolution model that tracks stellar rotation and tides together
short: A model of pairs of stars that follows how each star's spin changes as it swells, transfers mass and feels its partner's tides.
field: astrophysics
tags:
- stellar rotation
- binary evolution
- tides
- angular momentum
- stellar models
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Predictions of merging binaries and of their spins could include rotation consistently, so that the spins of merged black holes and neutron stars would follow from the same physics as their masses.
target:
- metric: Surface rotation rate of single and binary stars versus observed rotation in a held-out set of stars, mean absolute error in km/s
  goal: ≤ 20 km/s
- metric: Final spin of the merged remnant versus detailed reference models for a held-out set of binaries, mean absolute error
  goal: ≤ 0.1
- metric: Wall time for one binary to the end of evolution, one CPU core
  goal: ≤ 30 min
compute: Calibration needs many detailed evolution runs on a CPU cluster. A single binary run takes under an hour on one core.
starting_points:
- name: MESA
  url: https://docs.mesastar.org
  note: A public stellar evolution code that includes rotation and binary mass transfer, a reference for the physics.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Stars spin, and their spin changes as they age. Rotation mixes material inside the star, drives winds, and changes how the star swells. In a close pair, tides exchange angular momentum with the orbit, and mass transfer carries spin from one star to the other. These effects interact, and their combined outcome sets the spin of the final stars.

Most binary models include one or the other, and the coupling between them is often treated crudely. The result is that predicted spins of merging stars, and of the black holes they leave behind, are uncertain and hard to compare with observations.

The problem asks for a binary evolution model that tracks rotation and tides together with mass transfer. It must reproduce observed rotation in held-out stars and must give final spins that agree with detailed models of binaries.

## Why it matters

Gravitational-wave teams use predicted spins of merged black holes to interpret the spins they measure. Stellar astrophysicists use the rotation model to explain the spins of stars in close pairs.

## The benchmark

Status: **needed**.

Reference rotation rates come from published surveys of stellar rotation. Final spins come from detailed binary runs with a public stellar code at starting conditions held back by the benchmark keepers, chosen after the model is frozen. The harness reports the rotation and spin errors on the held-out sets and times one binary on the stated CPU core.

## What exists today

Single-star models with rotation are used widely and reproduce many features of observed stars. Binary models with mass transfer exist, but most treat rotation simply or ignore it. Predictions for the spins of merged compact objects differ between groups and depend on assumptions about angular momentum transport that are not well known.

## Where to start

Start from a single-star rotation model and add the tidal and mass-transfer couplings for a binary. Calibrate the angular momentum transport on observed rotation rates, and check the spin of the merged remnant against detailed runs at held-back starting conditions. Test the timing on a set of binaries. Publish the model, the calibration and the reference runs.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a model that meets the rotation line for single stars, and to a documented comparison of final spins for one range of mass ratio.
