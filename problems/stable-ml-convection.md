---
id: stable-ml-convection
title: A machine-learned cloud scheme that stays stable for a century
short: Replace a climate model's convection and cloud physics with ML trained on storm-resolving simulations, and run it stably for 100 years.
field: climate
tags: [parameterization, climate models, hybrid ML, ClimSim]
difficulty: 75
benchmark: draft
status: open
unlocks: Climate projections where clouds come from physics-resolving simulations instead of hand-tuned guesses.
target:
  - metric: Online run, coupled to the host climate model
    goal: ≥ 100 simulated years with no crash, and global-mean temperature drift ≤ 0.1 K per century
  - metric: Online RMSE vs the storm-resolving reference, precipitation and near-surface temperature
    goal: ≤ the conventional scheme's RMSE, for both
  - metric: Climate response to +4 K sea-surface warming
    goal: Within the reference's uncertainty range
  - metric: Cost per simulated year, same hardware
    goal: ≤ the conventional scheme's
compute: Training runs of hundreds of GPU-hours; online tests in the host model on a modest cluster.
starting_points:
  - name: ClimSim
    url: https://leap-stc.github.io/ClimSim/
    note: A large open dataset from a multi-scale climate model, built for exactly this.
  - name: NeuralGCM
    url: https://github.com/neuralgcm/neuralgcm
    note: Hybrid physics–ML atmosphere model; shows stable long runs are achievable.
  - name: ACE
    url: https://github.com/ai2cm/ace
    note: Fast ML climate emulator. A different route, with useful stability tricks.
proposed_by: simulateverything
added: 2026-12-01
---

## The short version

Climate models divide the atmosphere into boxes tens of kilometres wide. Thunderstorms and clouds are smaller than a box, so the model can't see them. Instead it uses a "parameterization": a hand-built recipe that guesses what the clouds in each box are doing. These recipes are the largest source of disagreement between climate models about how much the planet will warm.

We can simulate clouds properly at high resolution, just not for the whole planet for a hundred years. Machine learning can learn the small scales from those detailed simulations. It works beautifully offline. Plug it into a running climate model, though, and small errors feed back on themselves until the model drifts or crashes.

This problem asks for an ML scheme that survives a century online and makes the climate better, not just the offline score.

## The benchmark

Status: **draft**. The benchmark uses an open host model and an open storm-resolving reference, runs the submission online for 100 years, and compares, on years of reference simulation held out from training, climatologies and a warming experiment against the reference and the conventional scheme.

## Where to start

- Enforce conservation of energy and water by construction.
- Train with the model in the loop, not only on offline snapshots.
- Small, well-conditioned networks often beat big ones online.

## What counts

A reproduced 100-year run meeting all four targets.
