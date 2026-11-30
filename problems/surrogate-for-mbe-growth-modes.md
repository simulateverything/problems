---
id: surrogate-for-mbe-growth-modes
title: A learned surrogate for molecular beam epitaxy growth modes
short: A fast trained model that predicts how a crystal layer will grow on a substrate, learned from many slower simulations.
field: materials
tags:
- epitaxy
- surrogate-model
- growth-modes
- machine-learning
- thin-films
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Growers could scan substrate temperature and flux in seconds, and only run the lab reactor on the few settings that look promising.
target:
- metric: Growth mode label (layer-by-layer, island or step flow) against kinetic Monte Carlo on held-out settings
  goal: ≥ 95 % agreement
- metric: Roughness after 20 monolayers against kinetic Monte Carlo on held-out settings
  goal: Error ≤ 10 %
- metric: Time to give one prediction, one laptop CPU
  goal: ≤ 1 second
compute: Generating training data needs thousands of kinetic Monte Carlo runs, which is a few GPU-days. Training and prediction are cheap after that.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In molecular beam epitaxy, a crystal is grown one layer at a time by directing beams of atoms at a heated substrate. Whether the film grows as smooth layers, as islands or as steps depends on temperature, flux and the substrate. Each of these modes gives a very different surface, and growers often need hours of tuning to reach the one they want.

Detailed kinetic simulations describe these modes well, but each run is slow. Growers would like to scan many settings before they book the reactor.

The ask is a surrogate, a trained model that maps growth conditions to the growth mode and roughness, learned from simulated data. It should be checked on settings it never saw in training, and should say when a setting is outside the range it knows well.

## Why it matters

Thin film growers at research labs and device fabs would use it on day one. They would scan a grid of temperatures and fluxes, pick a few conditions that look promising, and run only those in the reactor.

## The benchmark

Status: **needed**.

Reference data for training come from kinetic Monte Carlo runs over a fixed set of rate tables, which the code author generates. The benchmark keepers hold back a held-out set of rate tables and conditions that are not released, and the surrogate is tested only on those.

The harness reports the mode agreement and the roughness error on the held-out set, and times one prediction on a laptop CPU.

## What exists today

Kinetic Monte Carlo codes give the growth modes directly, but each run takes hours. Simple phase maps from theory place the boundaries between modes for a few materials, but they do not give roughness or cover many rate sets. No open surrogate is known to me that covers several materials and is checked against held-out kinetic runs.

## Where to start

Generate a training set with a kinetic Monte Carlo code over a grid of temperature, flux and rate ratios, and keep the random seeds. Train a small model that predicts the mode and the roughness, and report calibration, not just accuracy. Hold back whole rate tables during testing, since a random split tests only nearby settings. Add a check that flags inputs far from the training data.

## What counts

Meeting the target needs the mode agreement, the roughness error and the timing together. Partial results are a trained surrogate that passes the held-out mode test on one material, and a clear out-of-range flag.
