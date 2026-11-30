---
id: hot-tail-runaway-seed-model
title: Predictor of the runaway electron seed after a disruption
short: A model of how many fast electrons are born in the first moments of a disruption, which decides how big a runaway beam can grow.
field: plasma
tags:
- runaway electrons
- hot tail
- seed
- disruption
- kinetic
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: The size of the beam seed could be set by a calculation for each scenario, which narrows the spread in predicted beam currents.
target:
- metric: Seed runaway density vs a kinetic reference (Fokker-Planck calculation) on held-out disruption cases, relative error
  goal: ≤ 30 %
- metric: Seed size and beam current outcome vs measured runaway beams, held-out devices, relative error
  goal: ≤ 40 %
- metric: Time per scenario, one 64-core CPU node
  goal: ≤ 1 min
compute: Kinetic reference runs on a cluster to build the training set. The final model is meant to run on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A disruption can cool the plasma so fast that the fast electrons in it cannot follow the cooling. In that state, the electrons in the tail of the speed distribution are left behind at high speed. These left-behind electrons are the seed of a runaway beam. The number of seeds set how big the beam can grow later.

The seed depends on how fast the plasma cools and on the plasma density and current. It is a kinetic effect, and the rate changes steeply with the cooling time. Kinetic codes capture it, but they are slow, and simple estimates can be wrong by a large factor.

The problem asks for a model of the seed density that matches a kinetic reference on held-out disruption cases, and that predicts the beam outcome on measured devices.

## Why it matters

Mitigation planners need the seed to know whether a planned shutdown is likely to make a dangerous beam. On day one, a team could compare two shutdown plans and see which one makes fewer seeds.

## The benchmark

Status: **needed**.

The reference is a set of kinetic seed calculations for a range of cooling times, densities and currents, and measured beam currents from public disruption data. The held-out cases are chosen before the model is built, and a further set is generated after the model is frozen. The harness reports the seed error and the beam outcome error on that set, and times one scenario on one 64-core node.

## What exists today

Analytic hot-tail formulas exist and give the seed scale in simple cases. They are used in planning, and they can be off by a large factor when the cooling is not uniform. Kinetic codes compute the seed accurately for a given case, but are not used as fast predictors. Checks against measured beams are limited, since the seed is hard to measure.

## Where to start

Start with the analytic seed formula and compare it with the kinetic reference for uniform cooling. Find where it breaks, usually at non-uniform cooling or at high density. Add a correction on the reference set, and test it on the held-out cases. Keep the measured-device comparison as a separate step. Report the cases where the seed is off by more than the target.

## What counts

A model that meets the seed, outcome and timing targets on the held-out cases meets the problem. Partial credit goes to a model that matches the seed in uniform cooling only, or one that predicts the beam outcome on one device.
