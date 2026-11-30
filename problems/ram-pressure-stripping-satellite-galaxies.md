---
id: ram-pressure-stripping-satellite-galaxies
title: A subgrid model for gas stripped from satellite galaxies
short: A model for how a galaxy falling into a cluster loses its gas to the hot surroundings, so satellite galaxies in simulations run out of fuel at the right rate.
field: cosmology
tags:
- ram-pressure
- satellite-galaxies
- subgrid
- galaxy-clusters
- gas-stripping
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Cluster galaxy counts and their star formation could be predicted from simulations, which would tie the gas models to cluster surveys.
target:
- metric: Gas mass lost by a satellite galaxy vs a high-resolution hydrodynamic reference on the same orbit, measured on one 64-core CPU node
  goal: ≤ 15% difference
- metric: Quenched fraction of satellites in halos above 10¹⁴ solar masses vs an observed cluster compilation
  goal: within 5 percentage points
- metric: Overhead of the stripping step relative to the gravity step, one 64-core CPU node
  goal: ≤ 5%
compute: A CPU cluster for the box runs and a high-resolution reference run on a smaller allocation for each orbit.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A galaxy that falls into a cluster moves through hot, thin gas. That gas pushes on the galaxy's cold gas and can strip it away, which starves the galaxy of the fuel it needs to form stars. This process is called ram-pressure stripping, and it is one reason galaxies in clusters are redder and quieter than those in the field.

A cosmological simulation cannot resolve the boundary between the galaxy and the hot gas. Subgrid models estimate how much gas is removed from the orbit and the local gas density. Simple criteria are fast, but they often strip too much or too little, depending on the orbit and the galaxy mass.

The ask: a stripping model that matches a high-resolution reference on the same orbits, and reproduces the quenched fraction of satellites in massive halos at low cost.

## Why it matters

Cluster surveys measure how many galaxies have stopped forming stars. On day one, a team would run a set of cluster boxes with this model and compare the quenched fraction with survey data.

## The benchmark

Status: **needed**.

The reference is a high-resolution hydrodynamic run of the same satellite on the same orbit, using seeds chosen after the model is frozen for the test orbits. The observed quenched fraction comes from a published cluster compilation. The harness reports the gas mass difference against the reference, the quenched fraction offset in massive halos, and the step overhead on one 64-core CPU node.

## What exists today

Ram-pressure stripping is modelled in several simulation codes, usually with a simple criterion that compares the restoring force on gas with the pressure from the hot halo gas. These criteria match high-resolution runs for some orbits and not others. Quenching in clusters is often matched by tuning other feedback rules, which makes the stripping effect hard to isolate.

## Where to start

Begin with a simple stripping criterion and test it on a single satellite on a fixed orbit, against a high-resolution run. Measure the gas mass lost as a function of orbit and galaxy mass. Improve the criterion where its error is largest, and keep the rule simple enough to run every step. Then apply it in a cluster box and compare the quenched fraction with published data, keeping the other feedback rules fixed to isolate its effect.

## What counts

A solution meets the target when the gas mass, quenched fraction and overhead lines are all met. Partial credit goes to a criterion that meets the gas mass line on a few orbits, or one that meets the quenched fraction line with a larger orbit error.
