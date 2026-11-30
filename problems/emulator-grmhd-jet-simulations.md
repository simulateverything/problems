---
id: emulator-grmhd-jet-simulations
title: Emulator for the outputs of black hole jet simulations
short: A learned model that predicts the jet power and disk output of a full magnetised simulation from a few input settings, so many cases can be explored quickly.
field: astrophysics
tags:
- emulator
- jets
- grmhd
- machine learning
- black holes
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Observers could fit jet and disk models to radio and X-ray data directly, by asking the emulator for the predicted output at any spin and field strength.
target:
- metric: Error in log10 of jet power versus full simulations on a blind set of settings not used in training
  goal: ≤ 0.2 dex
- metric: Error in the time-averaged disk luminosity versus full simulations on the same blind set
  goal: ≤ 15 %
- metric: Prediction time for one set of inputs, one laptop CPU
  goal: ≤ 1 s
compute: Generating training data needs a few hundred full simulations, each several GPU-days, which is the main cost. Training the emulator takes a few GPU-hours.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Simulations of jets from black holes tell us how much power the jet carries, and how the disk around the hole responds. Each run depends on the black hole spin, the strength of the magnetic field, and the thickness of the disk. A single run takes days on a graphics card, so only a small part of the input space is explored.

Observers want to compare models with X-ray and radio data, which needs predictions across the whole space. Interpolating between a few runs misses the sharp changes that appear when the magnetic field reaches a threshold.

The problem asks for an emulator that predicts jet power and disk luminosity from the input settings. It must be trained on full simulations, tested on blind settings, and must give honest error bars that grow where the training data are sparse.

## Why it matters

High-energy astrophysicists use these predictions to fit models to observed jets and disks. Theorists use the emulator to find which settings produce a given outcome. Both groups need many predictions, which the full simulations cannot supply.

## The benchmark

Status: **needed**.

Reference outputs come from full simulations run by the benchmark keepers with a public code, at settings chosen after the emulator is frozen. These blind settings are never used for training. The harness reports the log error in jet power and the relative error in disk luminosity on that set. It times prediction on the stated CPU.

## What exists today

Published studies give jet power as a function of spin and field strength for a few families of simulation. These fits are useful but are valid only near the parameter ranges they were built from. Learned emulators for black hole flows exist in research papers, but most are not tested on blind runs, so their reliability at the edges of the input space is unknown.

## Where to start

Choose a small set of input settings that spans spin, field strength and disk thickness, and run full simulations at those settings. Train an emulator that predicts the time-averaged outputs, and add an uncertainty estimate that grows away from the training points. Keep a set of blind settings, chosen after the emulator is frozen, and report errors on them. Where the errors are large, run more simulations and retrain. Publish the training data and the emulator.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to an emulator that meets the jet-power line over part of the input space, and to an uncertainty estimate that is shown to be honest on blind settings.
