---
id: linear-gyrokinetic-growth-emulator
title: Trained emulator for linear gyrokinetic growth rates
short: A trained model that predicts how fast the first small instabilities grow in a tokamak, matching full linear calculations at a tiny fraction of the cost.
field: plasma
tags:
- gyrokinetics
- linear instability
- emulator
- tokamak
- turbulence
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Scans for turbulence onset across many tokamak profiles could run in minutes, so designers see where instabilities switch on.
target:
- metric: Growth rate and frequency vs a full linear gyrokinetic eigenvalue solve, held-out profiles
  goal: Within 5% on the dominant mode
- metric: Correct identification of the most unstable mode vs the full solve, held-out profiles
  goal: ≥ 95% of cases
- metric: Evaluation time per radial location, one laptop CPU
  goal: ≤ 1 ms
compute: The training set comes from full linear eigenvalue solves on many profiles, which is modest on a CPU cluster. Evaluation is quick.
starting_points:
- name: GX
  url: https://bitbucket.org/gyrokinetics/gx
  note: GPU-native gyrokinetic code that can generate linear reference cases.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Small instabilities in a tokamak grow when the plasma gradients are steep enough. Which instability wins, and how fast it grows, decides how much turbulence follows and where the heat leaks. Linear gyrokinetic calculations find the growth rate by solving an eigenvalue problem at each radius.

The linear solves are much cheaper than full nonlinear turbulence simulations, but a scan over profiles and radii still needs many of them. Simple rules capture the trend in some regimes and fail in others.

This problem asks for an emulator that predicts the dominant growth rate and mode for a given profile and radius, matching the full linear solve on held-out cases, and running in about a millisecond.

## Why it matters

Turbulence and transport teams use linear growth rates to decide where to run expensive nonlinear simulations. On day one, a team would scan a set of profile candidates and pick the ones where the emulator predicts the strongest instability.

## The benchmark

Status: **needed**.

Reference data are dominant growth rates and frequencies from full linear gyrokinetic solves on a public set of tokamak profiles. A held-out set of profiles is generated with a fixed seed after the emulator is frozen, and each one is checked against a full linear solve. The set includes profiles near the boundaries between instability types.

The harness reports growth-rate error, mode identification and evaluation time on one laptop CPU.

## What exists today

Linear gyrokinetic codes are established and accurate. Reduced models for linear growth rates are used widely and are fast, but they are less accurate near mode boundaries. Honest status: the linear physics is well understood, and fast models are good in most regimes, but a trained emulator with checked mode identification across regimes is less common.

## Where to start

Generate linear solves on a spread of profiles with an open gyrokinetic code. Fit a model that takes the local gradients, shear and collisionality, and predicts the growth rate and mode. Use classification and regression together, and test near the mode boundaries. Report the mode identification error separately from the rate error.

## What counts

An emulator that meets the rate and mode targets on held-out profiles, and evaluates in a millisecond on one laptop CPU, meets the goal. Partial credit goes to an emulator that meets the rate target for one mode type only.
