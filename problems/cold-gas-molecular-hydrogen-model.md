---
id: cold-gas-molecular-hydrogen-model
title: A cold gas and molecular hydrogen model for cosmological boxes
short: A model that tracks the cold, dense gas where stars form, including the molecular hydrogen that makes the stars, in a whole cosmological box.
field: cosmology
tags:
- molecular-hydrogen
- cold-gas
- star-formation
- subgrid
- galaxies
difficulty: 74
benchmark: needed
status: open
reviewed: false
unlocks: Galaxy surveys that measure cold gas could be compared with simulations directly, which would test how stars form in the models.
target:
- metric: Molecular hydrogen mass per galaxy vs a public survey compilation, galaxies above 10⁹ solar masses
  goal: within 0.3 dex
- metric: Molecular gas mass vs star formation rate relation vs public survey data
  goal: within 0.3 dex in each bin
- metric: Time for 1000 steps of a 50 Mpc box with the model, one H100 GPU
  goal: ≤ 2 days
compute: A GPU cluster for the main box runs. Each calibration step is a full box.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Stars form from cold, dense gas, and most of that gas is molecular hydrogen. Simulations usually do not track it. They use a rule that turns dense gas into stars with no check on whether the gas is molecular. Surveys now measure cold gas directly, and models that cannot predict it are hard to test.

Adding a molecular model means tracking how gas shields itself from ultraviolet light, how it cools, and how it forms molecules on dust grains. Each of these needs a subgrid approximation, and the approximations interact. The model must also cost little enough to run in a full box.

The ask: a cold gas and molecular hydrogen model that runs in a 50 Mpc box, matches public molecular gas data, and adds a small cost to the simulation.

## Why it matters

Teams studying how galaxies use their gas need the cold phase right. On day one, a group would run a box with this model and compare the molecular gas in its galaxies with survey data.

## The benchmark

Status: **needed**.

The targets are published, measured values from public surveys of molecular and atomic gas in galaxies. Test boxes use seeds chosen after the model is frozen. The harness reports the molecular mass offsets for galaxies above 10⁹ solar masses, the offsets in the molecular gas and star formation relation, and the time for 1000 steps of a 50 Mpc box on one H100 GPU.

## What exists today

Several codes track molecular hydrogen with subgrid models, and smaller-scale simulations of gas clouds track it in more detail. Comparisons with survey data are made for a limited set of galaxies. Full-box models are costly and few have been tested against molecular gas data over a wide mass range.

## Where to start

Begin with a simple molecular fraction model that depends on gas density and shielding, and test it on single galaxies. Compare the molecular mass with survey data. Add the relation between molecular gas and star formation, and check that the offsets stay within the target. Move to a full box and measure the time per step on one GPU. Remove any term that costs time without changing the result.

## What counts

A solution meets the target when the molecular mass, relation and time lines are all met. Partial credit goes to a model that meets the molecular mass line on single galaxies, or one that meets the relation line in a smaller box.
