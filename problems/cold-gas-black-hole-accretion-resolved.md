---
id: cold-gas-black-hole-accretion-resolved
title: Black hole accretion from resolved cold gas in galaxies
short: A method that follows the cold gas near a black hole in a galaxy-scale simulation, so accretion comes from the gas that really falls in, not from a rule.
field: cosmology
tags:
- black-holes
- accretion
- cold-gas
- galaxy-scale
- gas-dynamics
difficulty: 78
benchmark: needed
status: open
reviewed: false
unlocks: Black hole growth and its feedback could be simulated without a calibrated accretion rule, which would test the rules used in large boxes.
target:
- metric: Black hole accretion rate vs an observed luminosity and mass relation for nearby active galaxies, in a galaxy-scale simulation
  goal: within 0.3 dex
- metric: Gas inflow rate at 10 pc from the black hole vs a high-resolution reference run of the same galaxy
  goal: ≤ 30% difference
- metric: Wall time for 1 Gyr of a galaxy-scale run with a 10 pc gas cell, 64 H100 GPUs
  goal: ≤ 2 weeks
compute: A GPU cluster of about 64 cards for each galaxy run. Reference runs need many more cells and so are a larger cost.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A galaxy holds a black hole at its centre, but the gas that feeds it sits at scales of parsecs to tens of parsecs. Large cosmological boxes cannot resolve that gas. Galaxy-scale simulations can, but they are far more costly, and the gas flows at those scales are turbulent and clumpy.

Methods for following the cold gas must track how it cools, how turbulence moves it inward, and how it changes as the black hole heats it. Each of these processes sets the accretion rate. If the gas is too smooth, the rate is too low. If it is too clumpy, the rate fluctuates in ways that are hard to compare with observations.

The ask: a galaxy-scale simulation that follows cold gas to the black hole, matches the observed accretion relation for nearby galaxies, and runs 1 Gyr in a set time on 64 GPUs.

## Why it matters

Black hole growth is one of the main unknowns in galaxy formation. On day one, a team would run a galaxy with this method and compare its accretion history with observations of active galaxies.

## The benchmark

Status: **needed**.

The observed accretion relation comes from published measurements of nearby active galaxies. The reference is a high-resolution run of the same galaxy that resolves the inflow at 10 pc, using seeds chosen after the method is frozen. The harness reports the accretion relation offset, the inflow difference from the reference, and the wall time for 1 Gyr on 64 H100 GPUs.

## What exists today

Galaxy-scale simulations that follow gas to the central black hole exist, but they cover a small number of galaxies. Their accretion rates are compared with observed luminosities, and some studies show clumpy inflow with large swings. Long runs at 10 pc resolution are expensive and rarely repeated, so the effect of the set-up is seldom tested across many galaxies.

## Where to start

Set up an isolated galaxy with a black hole at a modest resolution, and follow the cold gas inflow near the centre. Measure the accretion rate over time and compare it with observed relations. Increase the resolution near the black hole in steps, and find where the inflow stops changing. Check the time per step on 64 GPUs, and plan the 1 Gyr run from those numbers. Record the scatter in accretion rate as well as its mean.

## What counts

A solution meets the target when the accretion relation, inflow and wall time lines are all met. Partial credit goes to a method that meets the accretion relation for one galaxy, or one that meets the inflow line at a coarser resolution with the difference stated.
