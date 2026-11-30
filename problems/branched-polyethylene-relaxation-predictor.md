---
id: branched-polyethylene-relaxation-predictor
title: Relaxation predictor for branched polyethylene from chain architecture
short: A model that reads the branching pattern of a polyethylene chain and predicts how slowly the melt relaxes.
field: soft-matter
tags:
- branching
- polyethylene
- relaxation
- architecture
- polymer melt
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Producers could tune branch content to get a target flow and strength before running a plant trial.
target:
- metric: Relaxation spectrum of branched polyethylene melts against measured spectra for held-out grades
  goal: ≤ 20 % mean error over the frequency range
- metric: Zero-shear viscosity of held-out branched grades, against measured values
  goal: ≤ 0.2 decades error in log₁₀
- metric: Wall time to predict one architecture, one 64-core CPU node
  goal: ≤ 5 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: Measured data sets are public in the literature. Validation needs a laptop CPU. Full architecture simulations need several GPU-days each.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Can build branched bead-spring melts for reference simulations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Polyethylene can carry side branches along its backbone. Long branches act like anchors, and they slow the relaxation of the whole chain in ways that a simple length count does not capture. Two melts with the same average chain length can flow very differently, depending on where the branches sit.

The effect is difficult to model. Branch position, branch length and the spread of both all matter. Simulations of branched chains are costly, and simplified theories tend to miss the slow tail that controls processing.

The task is a predictor that takes the branch architecture of a polyethylene chain and returns its relaxation spectrum and zero-shear viscosity. It must match measured spectra for grades not used in building it, and it must run in minutes on a CPU node.

## Why it matters

Polyethylene producers set branch content to balance flow and strength. On day one, a predictor lets them compare candidate architectures from a catalyst design before making any polymer.

## The benchmark

Status: **needed**.

The reference is published linear viscoelastic data for branched polyethylene grades, together with branch distributions measured by standard methods. The held-out part is a set of grades left out of training. The harness compares predicted spectra and viscosities with the measured values and reports the run time on one 64-core CPU node.

## What exists today

Hierarchical tube models for branched melts exist and are used in industry, and they describe the long-time behaviour of many grades. They need grade-specific fitting and often fail for unusual branch patterns. A general, validated predictor from architecture is not yet common.

## Where to start

Start with a simple comb-type architecture and a published tube-model treatment for branches. Compare its spectrum with a measured grade. Add the branch distribution from measured data and fit the few free constants on training grades. Then test on held-out grades with different branch patterns, and report where the predictor fails.

## What counts

A predictor meets the target if it passes the spectrum, viscosity and run-time lines on held-out grades. Partial credit goes to a predictor that passes the viscosity line for grades with one branch type.
