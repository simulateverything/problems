---
id: subgrid-turbulent-metal-mixing
title: A subgrid model for turbulent mixing of metals
short: A small model that spreads heavy elements through gas the way turbulence does, so metals do not stay trapped where they were made.
field: cosmology
tags:
- turbulence
- metal-mixing
- subgrid
- hydrodynamics
- chemistry
difficulty: 29
benchmark: needed
status: open
reviewed: false
unlocks: Simulations of galaxy chemistry could drop a common artificial pattern in metal maps and gas abundances.
target:
- metric: Scatter in gas metal abundance at fixed gas density vs a high-resolution reference box, on one 64-core CPU node
  goal: ≤ 0.1 dex
- metric: Metal profile around a galaxy at 10 to 100 kpc vs a high-resolution zoom run
  goal: ≤ 20% difference
- metric: Cost of the mixing step relative to the hydrodynamics step, one 64-core CPU node
  goal: ≤ 5%
compute: A CPU node for the box tests and a high-resolution reference run on a larger allocation.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Simulations transfer metals between gas cells in a way that does not match the real mixing. Real gas is turbulent. Heavy elements made in stars are spread by eddies that the simulation cannot resolve, and this spreading sets how smooth the metal map looks.

Without a subgrid model, metals stay in the cells where they were made. This leaves sharp patches of high metallicity, which affect cooling and the colours of stars that form later. A mixing model adds a small amount of diffusion, but too much smears out real features.

The ask: a subgrid mixing model that gives the right metal scatter and profiles, with a cost small compared with the hydrodynamics.

## Why it matters

Groups that compare simulated metal maps with observed galaxies need the scatter right. On day one, a team would run a set of galaxy boxes with this model and compare the metal profiles with observed galaxies.

## The benchmark

Status: **needed**.

The reference is a high-resolution box run with the same physics, where turbulence is resolved better. Test boxes use seeds chosen after the model is frozen. The harness reports the metal scatter at fixed density, the profile difference at 10 to 100 kpc against a zoom reference, and the cost of the mixing step on one 64-core CPU node.

## What exists today

Several codes use diffusion models for metals, and some use turbulent closures from the literature. Their effect on metal scatter is shown in a few tests. The choice of diffusion strength is usually set to match one profile, and its effect on the scatter is not always tested. Costs are often small, but not always measured.

## Where to start

Begin with a simple diffusion model on the gas cells and measure the metal scatter against the reference box. Change the diffusion strength and find the value that matches the scatter. Check the galaxy profile against a zoom run to confirm that the mixing is not smearing real features. Measure the cost of the step, and try a cheaper form if it is large.

## What counts

A solution meets the target when the scatter, profile and cost lines are all met. Partial credit goes to a model that meets the scatter line in a box, or one that meets the profile line without the cost line.
