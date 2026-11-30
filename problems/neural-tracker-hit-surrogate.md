---
id: neural-tracker-hit-surrogate
title: Neural surrogate for charged-particle hits in a silicon tracker
short: A learned model that produces the hits left by charged particles in a silicon tracker, in place of a full Geant4-based simulation.
field: particle
tags:
- fast-simulation
- silicon-tracker
- generative-models
- detector-simulation
- surrogate
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Analyses that need many simulated tracks could use hit-level samples at a small fraction of the cost, with their resolution checked against the full simulation.
target:
- metric: Distributions of hit multiplicity per layer and cluster width against the full simulation for the same particles, χ² per bin over 20 bins, 10⁶ tracks
  goal: ≤ 1.2× full simulation
- metric: Track momentum resolution after reconstruction, relative difference against the full simulation
  goal: ≤ 3%
- metric: Time per track on one H100 GPU, against the full simulation on one 64-core CPU node
  goal: ≤ 0.01× full simulation time
compute: Training on several million simulated tracks, which needs a full detector simulation once. Sampling is cheap.
starting_points:
- name: Geant4
  url: https://geant4.org
  note: Toolkit that produces the full simulation used as the reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A charged particle passing through a silicon tracker leaves a set of hits in each layer. The hit pattern depends on the particle's momentum and direction, on the magnetic field, on the sensor geometry and on the material it has crossed. Full simulation of these hits, through the detector material with a transport code, is one of the largest costs in an experiment's simulation, and it is spent mostly on tracks that analyses use only in summary form.

A learned surrogate can produce the hit pattern from the particle's kinematics, but it has to reproduce the correlations between layers and the tails of the cluster shapes that the reconstruction uses. Errors in these tails bias the track resolution, which is the quantity analyses care about.

The ask is a surrogate that produces tracker hits for charged particles, reproduces the full simulation's hit distributions and track resolution, and runs at the stated fraction of the full simulation's cost.

## Why it matters

Track reconstruction efficiency and momentum resolution enter almost every precision measurement. Fast hit-level samples let detector groups study these effects with more statistics and faster design iterations.

## The benchmark

Status: **needed**.

The reference is a full simulation of a published tracker geometry and magnetic field with a standard transport code, for a set of single-particle and jet samples. The held-out part is a set of momenta and angles not used in training, chosen after the surrogate is frozen. The harness compares hit distributions, cluster widths and the track resolution after a standard reconstruction, and times sampling on one H100 GPU against the full simulation on one 64-core CPU node.

## What exists today

Parametrized fast simulations, such as the Delphes-style tracking emulators and the ATLAS and CMS fast simulation chains, are used widely, but they do not produce detailed hit patterns. Generative models for calorimeter and tracker hits have been studied in research papers, and they reproduce many distributions. Matching the tails of cluster shapes and the track resolution at full detector precision is still open.

## Where to start

Train a generative model on the hits of single muons in a simple cylindrical tracker, using a full simulation as the reference. Compare hit multiplicities and cluster widths. Add pions and electrons, and test the track resolution after a simple reconstruction. Then check the held-out momenta and angles, and record the regions where the tails disagree.

## What counts

The surrogate meets the target when its hit distributions and track resolution match the full simulation on the held-out tracks, at the stated speed. Partial credit goes to matching hit distributions for single muons in one geometry, and to a documented failure map that shows where the tails disagree.
