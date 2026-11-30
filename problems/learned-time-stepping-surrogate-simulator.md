---
id: learned-time-stepping-surrogate-simulator
title: A learned time-stepping surrogate for N-body runs
short: A neural network that takes over part of the time stepping in a simulation, so each step is cheap, while the answer still matches a full N-body run.
field: cosmology
tags:
- machine-learning
- surrogate
- time-stepping
- n-body
- neural-network
difficulty: 76
benchmark: needed
status: open
reviewed: false
unlocks: Simulations could be made cheap enough to fill large cosmology parameter grids, which is the main cost in many survey analyses.
target:
- metric: Particle positions at z = 0 vs a full N-body reference on fresh initial conditions, measured as the 90th-percentile displacement in units of the mean particle spacing
  goal: ≤ 0.1
- metric: Matter power spectrum at k below 0.5 (h/Mpc) vs the reference, measured on one H100 GPU
  goal: ≤ 1%
- metric: Wall time for a 512³ particle box to z = 0, one H100 GPU, vs a full N-body run on the same card
  goal: ≤ 1/20 of the N-body time
compute: A GPU cluster for training data and training, and one GPU for test runs. Training needs many full N-body runs, which is the main cost.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Full N-body codes take many small time steps, and each step is a force calculation over all particles. A neural network can learn to predict the change over several steps from the current state. If it works, the simulation takes fewer steps, and each one is cheaper.

The problem is that errors add up over time, and a surrogate that is slightly wrong at each step can drift far from the true path. Training data must cover the states the surrogate will visit, including the dense regions where the largest halos form. Checking the errors after the fact is not enough, because the drift is only visible in the final state.

The ask: a learned time-stepping surrogate that keeps particle positions and the power spectrum close to a full N-body run, on fresh initial conditions, at a small fraction of the cost.

## Why it matters

Survey groups need many simulations to map a parameter space. On day one, a team would use this surrogate to fill a grid of cosmologies and compare it with a few full runs to confirm the grid.

## The benchmark

Status: **needed**.

Training data comes from full N-body runs with seeds chosen before the surrogate is built. Test initial conditions are fresh seeds chosen after the surrogate is frozen, and the reference is a validated full N-body code. The harness reports the 90th-percentile position error, the power spectrum error below 0.5 h/Mpc, and the wall time on one H100 GPU against a full run on the same card.

## What exists today

Machine-learned surrogates have been trained for some parts of N-body and for correcting approximate simulators. Most work reports good accuracy at fixed times or on the power spectrum alone. Drift over full runs and performance on dense regions are less often shown. Their cost depends heavily on training data, and training sets are rarely shared.

## Where to start

Build a set of full N-body runs at a few cosmologies, and save the particle states at each step. Train a small network to predict the change over several steps from the current state, and test it on one held-out run. Measure the drift in positions and power spectra as the run goes on. Add training data from dense regions where the drift is largest, and retrain. Check the surrogate on fresh seeds before moving to larger boxes.

## What counts

A solution meets the target when the position, power spectrum and wall time lines are all met on the stated hardware. Partial credit goes to a surrogate that meets the power spectrum line over a short run, or one that meets the position line at one cosmology.
