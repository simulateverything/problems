---
id: learned-ocean-eddy-transport
title: A learned rule for how ocean eddies carry heat
short: A trained rule that tells a coarse ocean model how fast eddies move heat across ocean currents, fitted to eddy-resolving simulations.
field: climate
tags:
- mesoscale eddies
- eddy parameterization
- ocean models
- machine learning
- heat transport
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Coarse climate ocean models could move heat and carbon the way eddy-resolving models do, which matters for the ocean's share of warming.
target:
- metric: Eddy heat flux across the Antarctic Circumpolar Current and western boundary currents, against eddy-resolving reference fluxes on hidden regions (relative error)
  goal: ≤ 20 %
- metric: Mean sea surface temperature and overturning in a coarse global run, against the eddy-resolving reference (RMS error)
  goal: ≤ 1 K and ≤ 2 Sv
- metric: Cost per model year compared with the standard eddy scheme, one 64-core CPU node
  goal: ≤ 1.3 times the standard cost
compute: A few GPU-weeks to fit on eddy-resolving data. Coarse global tests need a few CPU-weeks.
starting_points:
- name: MOM6
  url: https://github.com/NOAA-GFDL/MOM6
  note: An open ocean model with eddy parameterizations, where a learned rule can be tested.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Ocean currents and eddies a few tens of kilometres across carry heat, salt and carbon around the globe. Climate models are too coarse to see most of these eddies. Instead they use a parameterization, a rule that represents how the eddies move the water.

The standard rules assume the eddies mix water along the slope of the density surfaces, with a single coefficient. The coefficient is tuned, and it is known to be wrong in places such as the Southern Ocean and the western boundary currents. Eddy-resolving models capture the transport but are too costly for long climate runs.

This problem asks for a learned eddy transport rule that depends on the local flow and density structure. It should match eddy-resolving fluxes on hidden regions and produce a good coarse run at a cost close to the standard scheme.

## Why it matters

Climate and ocean modellers would use it on day one to get heat uptake and the overturning circulation right. These set how fast the ocean takes up heat and how fast the warming reaches the deep sea.

## The benchmark

Status: **needed**.

The reference is eddy-resolving simulations of the global or regional ocean, from which the eddy fluxes are diagnosed. The benchmark keepers hold back a hidden set of regions, generated after the rule is frozen. The harness reports the eddy flux errors on the hidden regions, the sea surface temperature and overturning errors in a coarse global run, and the cost on one 64-core CPU node.

## What exists today

The standard eddy transport scheme uses a single coefficient and a slope rule, and it is used in most climate ocean models. It works well in many places but misses the strong eddy fluxes in the Southern Ocean and the boundary currents. Learned versions have been tested offline. Few have been run in coarse global models for long periods.

## Where to start

Diagnose the eddy fluxes from an eddy-resolving run, using a standard filtering step. Compare the flux with the slope rule and find where it fails. Fit a rule with inputs such as the slope, the stratification and the eddy kinetic energy. Test in a coarse regional model first, then in a global run over several decades, and watch for drift.

## What counts

Meets the target if all three lines pass on hidden regions and in the global run. Partial credit for a rule that passes the flux line offline, or one that runs stably in a coarse model but misses the sea surface temperature line.
