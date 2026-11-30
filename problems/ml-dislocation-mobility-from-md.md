---
id: ml-dislocation-mobility-from-md
title: Learned dislocation mobility law from atomistic runs
short: A learned rule that says how fast a dislocation moves under a given stress and temperature, built from atomic simulations.
field: mechanics
tags:
- dislocation mobility
- machine learning
- molecular dynamics
- thermal activation
- plasticity
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Mesoscale plasticity codes could use a mobility law that reflects the real atomic behavior of new alloys, without a hand-made rule for each one.
target:
- metric: Dislocation velocity error against held-out molecular dynamics runs over 30 stress-temperature points, mean relative error
  goal: ≤ 20 %
- metric: 'Transfer test: error on a fourth alloy not used in training, against molecular dynamics'
  goal: ≤ 30 %
- metric: Evaluation time for one mobility value, one CPU core
  goal: ≤ 10 µs
compute: Generating training data needs a few thousand molecular dynamics runs on a GPU node, each a few hours. The learned model itself is small and runs on a single CPU core.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: The usual code for molecular dynamics runs of dislocation glide at a fixed stress.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Dislocation mobility is how fast a dislocation moves under a given shear stress and temperature. It is the rule that mesoscale plasticity codes need, and it depends on the atomic structure of the dislocation core and on the solutes around it. Small changes in alloy chemistry can change it a great deal.

Atomic simulations can measure mobility directly, but each run covers only a small stress and temperature window. Simple empirical rules, such as a power law in stress, are easy to use but often fail far from the fitted range. They also rarely carry over to a new alloy.

The task is to learn a mobility law from atomistic data. It should take stress, temperature, strain rate and a small set of composition features, and return a velocity with an error estimate. The law must match molecular dynamics on alloys it has not seen, and it must be cheap enough to call at every time step of a mesoscale code.

## Why it matters

Mesoscale plasticity modelers use mobility laws to predict strength and hardening. A learned law for a new alloy would let them include its atomic-scale behavior the same day they receive its interatomic potential.

## The benchmark

Status: **needed**.

Reference data come from molecular dynamics runs of a screw dislocation in a bcc metal under fixed shear stress, at several temperatures. Hold out 30 stress-temperature points and one full alloy that was not used for training. Freeze the model before the held-out runs are made.

The harness compares predicted velocities with the held-out molecular dynamics results and times one evaluation on one CPU core.

## What exists today

Empirical kink-pair models and power-law fits are used in many mesoscale codes. They describe one material well but usually need refitting for each alloy. Machine learning models have been tried on small datasets for pure metals, but there is little evidence that they transfer to new alloys or to stresses far from the training data.

## Where to start

Start with a pure bcc metal and build a grid of molecular dynamics runs over stress and temperature. Fit a simple model, such as a Gaussian process or small neural network, with the stress and temperature scaled by a known activation energy. Check the held-out error, then add composition features and test on a new alloy. Add an uncertainty output and test whether it is larger outside the training range.

## What counts

A model that meets all three targets counts as a full solution. Partial credit is given for a pure-metal model that meets the error target on held-out points, or for one that meets the evaluation time target and gives a valid uncertainty estimate.
