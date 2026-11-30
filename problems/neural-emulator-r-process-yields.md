---
id: neural-emulator-r-process-yields
title: Emulator for r-process yields from merger ejecta conditions
short: A fast learned model that predicts the heavy-element pattern made by ejected neutron-star material, given its temperature, density and proton fraction.
field: astrophysics
tags:
- emulator
- r-process
- machine learning
- nucleosynthesis
- neutron stars
difficulty: 38
benchmark: needed
status: open
reviewed: false
unlocks: A merger simulation could report the heavy-element pattern for every ejecta packet on the fly, and population studies could sweep many ejecta models at almost no cost.
target:
- metric: Error in log10 of abundance versus full network runs, averaged over mass numbers, on a held-out set of ejecta trajectories
  goal: ≤ 0.2 dex
- metric: Prediction time for one ejecta trajectory, one H100 GPU, batch of 10⁴
  goal: ≤ 1 ms per trajectory
- metric: Fraction of held-out trajectories with error above 0.5 dex in any element group
  goal: ≤ 5 %
compute: Generating training data needs many thousands of full network runs, which is a large but practical CPU cluster job. Training the emulator needs a few GPU-hours.
starting_points:
- name: XNet
  url: https://github.com/starkiller-astro/XNet
  note: A public reaction network that can generate the training and test runs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When two neutron stars merge, some of their material is flung out at high speed. As it expands and cools, neutrons are captured onto heavy nuclei in a process called the rapid neutron capture process, or r-process. This makes about half of the elements heavier than iron.

The final pattern depends on the starting conditions of each packet of ejected matter, especially its proton fraction, and on how fast it expands. Getting the pattern from a full reaction-network run takes too long to do for every packet in every simulation or every model in a population study.

The problem asks for an emulator, a fast learned model, that maps ejecta conditions to the final abundance pattern. The emulator must be trained on full network runs and must be tested on trajectories it has never seen, so that its errors can be trusted.

## Why it matters

Astrophysicists who model kilonovae and galactic element production use these patterns to compare merger models with the observed abundances of the Sun and old stars. A fast emulator lets them test many models against data in one afternoon.

## The benchmark

Status: **needed**.

Reference abundances come from full network runs on a set of thermodynamic histories generated with public network codes. The benchmark keepers hold back a set of trajectories chosen after the emulator is frozen, drawn from a different sampling of the conditions. The harness reports the average log abundance error and the fraction of trajectories with large errors. It times prediction on the stated GPU.

## What exists today

Full reaction networks give accurate patterns but are slow for large numbers of trajectories. Some groups have built fitting formulas and simple interpolations that cover a narrow range of conditions. Learned emulators for this task exist in research papers, but they are rarely tested on blind trajectories, so their reliability over the full range is hard to judge.

## Where to start

Sample ejecta conditions across the range of proton fraction, expansion timescale and entropy that merger models predict. Run a full network for each sample and keep the abundance pattern as the target. Train a model that predicts a compact representation of the pattern, such as a few principal components of log abundance. Check whether the errors depend on the sampling, and add samples where the model struggles. Keep a separate test set that is never used in training, and report errors on it.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to an emulator that meets the accuracy line for a single range of proton fraction, and to a documented test on blind trajectories that shows where the model fails.
