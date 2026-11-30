---
id: excited-state-ml-potential-photoisomerization
title: Machine-learned excited-state surfaces for photoswitch motion
short: Trains a fast learned model of an excited molecule's energy, so that long simulations of light-driven shape changes become affordable.
field: chemistry
tags:
- machine-learning
- excited-states
- photoisomerization
- potential-energy-surface
- dynamics
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Designers of light-switchable drugs and molecular machines could simulate how a molecule changes shape after it absorbs light, over nanoseconds, before making it.
target:
- metric: Mean absolute error of excited-state energies and forces vs multireference reference (CASPT2 or equivalent) on held-out geometries of 20-atom molecules
  goal: ≤ 0.1 eV and ≤ 0.3 eV/Å
- metric: Wall time for 1 ns of excited-state molecular dynamics of a 50-atom photoswitch, one H100 GPU
  goal: ≤ 1 day
- metric: 'Pass/fail: the model reproduces the energy gap in the crossing region of a reference photoswitch within 0.1 eV'
  goal: 'Yes'
compute: Training needs tens of thousands of multireference energies and forces, which is the expensive part. Once trained, the model runs on one GPU.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many light-driven processes start on an excited electronic state and then move along a new path of shapes. In a photoswitch, that path decides whether the molecule ends up in its other form. Simulating the path needs the energy and forces on the excited state at every step.

Those energies come from multireference calculations, which are accurate but very slow. Long simulations need millions of them, so the direct route is out of reach.

The task is to train a learned model of the excited-state energies and forces that is fast enough for long dynamics, accurate on geometries it has not seen, and correct near the region where two states come close.

## Why it matters

Teams designing photoswitches, light-activated drugs and molecular machines would use it on day one. They could compare how fast and how cleanly candidate molecules switch, and use the simulations to decide which structures to synthesise.

## The benchmark

Status: **needed**.

Reference data come from multireference calculations on geometries sampled along photoisomerisation paths of published photoswitches. Some geometries are held out and kept blind by the benchmark keepers, including geometries from paths not seen in training. The harness reports error on energies and forces and tests the crossing region separately on the stated GPU.

## What exists today

Learned potentials for ground states are now common and fast. Excited-state versions exist for small molecules, but training data are costly to make, and models often fail near conical intersections, where two states meet. Most published work covers a handful of molecules and short simulation times.

## Where to start

Begin with one small photoswitch and a dataset of multireference energies and forces along a single path. Train a model with separate outputs for each state and check its forces against finite differences. Add geometries from other paths, and test on held-out paths. Study the crossing region on its own, since errors there matter most for the outcome. Keep the training data and the splits under version control.

## What counts

Meets the target if the error line, the speed line and the crossing-region test all hold on held-out data. Partial credit goes to a model that is accurate away from the crossing region and clearly reports where it fails.
