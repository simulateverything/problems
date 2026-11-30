---
id: physics-informed-profile-evolution-operator
title: Neural operator for plasma profile evolution inside a transport code
short: A trained operator that predicts how temperature and density profiles evolve over time in a tokamak, fast enough to replace the slow step of a transport code.
field: plasma
tags:
- neural operator
- transport
- profile evolution
- tokamak
- physics-informed
difficulty: 65
benchmark: needed
status: open
reviewed: false
unlocks: Scenario and control studies could run full discharge simulations in minutes, with transport physics kept in the loop.
target:
- metric: Temperature and density profiles at the one-second mark vs a reference transport code, held-out discharges
  goal: Within 5% RMS
- metric: Conservation of total energy and particle number over a discharge, vs the reference code
  goal: Within 1%
- metric: Wall time for a 10 s discharge simulation, one H100 GPU
  goal: ≤ 1 min
compute: Training data come from many reference transport runs, which take a cluster for days. Inference runs on one GPU, and the cost is set by the number of time steps.
starting_points:
- name: TORAX
  url: https://github.com/google-deepmind/torax
  note: Differentiable tokamak transport simulator, a reference for training data and for the physics structure.
- name: JAX
  url: https://github.com/jax-ml/jax
  note: Automatic differentiation and GPU arrays, a practical base for training an operator with physics terms.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Inside a tokamak, the temperature and density profiles change over time as heat and particles move across the plasma. Transport codes solve this evolution step by step, and each step is costly because it includes many physics terms. Long discharges need many steps.

Neural operators learn the map from one profile to the next, and they can be far faster than a solver. But a learned map can break conservation laws or drift over a long run, and then the predictions look plausible while being wrong.

This problem asks for a trained operator that advances the profiles over a discharge, keeps energy and particles conserved, and matches a reference transport code on held-out discharges. It must run a ten-second discharge in about a minute on one GPU.

## Why it matters

Scenario and transport teams want faster discharge simulations for planning and control. On day one, a team would run the operator on a set of planned discharges and compare the profile history with the reference code for each one.

## The benchmark

Status: **needed**.

Reference data are profile histories from a reference transport code on a public set of discharges with known heating and fuelling. A held-out set of discharges is generated with a fixed seed after the operator is frozen, and each profile history is checked against the reference code. The test includes discharges with strong edge gradients.

The harness reports profile error, conservation error and wall time on one H100 GPU.

## What exists today

Transport codes such as TORAX are open and accurate, and learned surrogates for profile evolution have been reported for specific cases. Operators that keep conservation and are checked on held-out discharges are not yet common. Honest status: the reference is trusted and fast, but a general learned operator that holds over long discharges is still a research problem.

## Where to start

Generate profile histories with an open transport code over a range of heating and fuelling settings. Train an operator that predicts the change in profiles over a step, and add a loss term that penalizes energy and particle non-conservation. Test on held-out discharges over the full ten seconds, and report where the drift grows. Keep the reference code for training and checking.

## What counts

An operator that meets the profile and conservation targets on held-out discharges, and runs a ten-second discharge in a minute on one H100 GPU, meets the goal. Partial credit goes to an operator that meets the profile target over one second but drifts beyond that.
