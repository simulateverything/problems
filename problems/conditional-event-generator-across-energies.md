---
id: conditional-event-generator-across-energies
title: Conditional generative model of collider events across collision energies
short: One generative model that produces hadron collider events for any collision energy in a range, instead of one sample per energy.
field: particle
tags:
- conditional-generative-models
- collider-energy
- event-generation
- surrogate
- generative-models
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Cross sections and distributions at a new collision energy could be estimated from one trained model, which would help plan future colliders and compare energies.
target:
- metric: Distributions of final-state jet transverse momentum and invariant mass at an unseen energy against a full generator run at that energy, χ² per bin over 30 bins
  goal: ≤ 1.5× full generator
- metric: Total cross section at an unseen energy, relative difference against a full generator run
  goal: ≤ 3%
- metric: Time to generate 10⁶ events at a new energy, one H100 GPU
  goal: ≤ 5 min
compute: Training on samples from several collision energies, each produced by a full generator. The full generator runs are the main cost.
starting_points:
- name: Pythia
  url: https://pythia.org
  note: Generator that produces the full samples at several energies for training and tests.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A collider's energy determines which partons collide and how often. Full event generation at each energy is repeated work, because the physics is smooth in the energy but the generator starts again from the beginning each time. Studies of future colliders, and of how a measurement changes between energies, need samples at many energies.

A conditional generative model takes the energy as an input and produces events with the right distributions for that energy. The model must learn how the parton luminosities change with energy, and it must not interpolate badly between the energies used in training. Extrapolation beyond the training range is a particular risk.

The ask is a conditional model that produces hadron collider events at an unseen energy, with distributions and cross sections that match a full generator run at that energy within the stated limits.

## Why it matters

Planning of future collider programs and comparisons of measurements at different energies need event samples at many energies. A single conditional model would give these at a fraction of the cost, with a clear statement of its accuracy.

## The benchmark

Status: **needed**.

The reference is full generator runs for a set of energies at a fixed process, jet algorithm and parton distribution set. The held-out part is an energy inside the stated range that was not used in training, with its full run generated after the model is frozen. The harness compares distributions and total cross sections with the full run and times event generation on one H100 GPU.

## What exists today

Standard generators produce samples at each energy separately, and parton luminosity tables give rough scaling of cross sections with energy. Conditional generative models have been studied for simple processes and for phase-space sampling, with good results over narrow energy ranges. Models that cover a wide range of energies with full event detail are not yet validated.

## Where to start

Generate full dijet samples at three energies, and train a conditional model on two of them. Test interpolation at the third energy, and measure the cross section error. Then extend to a wider range of energies, and test the held-out energy at the edge of the range. Record how the error grows with distance from the training energies.

## What counts

The model meets the target when its distributions and cross sections match the held-out full run within the stated limits and the speed is met. Partial credit goes to an accurate interpolation between two energies, and to a measured error curve that shows how far the model can be trusted.
