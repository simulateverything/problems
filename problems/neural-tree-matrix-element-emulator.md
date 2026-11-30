---
id: neural-tree-matrix-element-emulator
title: Neural emulator for high-multiplicity tree-level QCD matrix elements
short: A learned model that predicts the squared matrix elements of many-jet QCD processes, for use as event weights in generation.
field: particle
tags:
- matrix-elements
- emulator
- qcd
- neural-networks
- event-generation
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Event weights for many-jet processes would cost a small fraction of the exact calculation, which speeds up generation for high-multiplicity samples.
target:
- metric: Predicted squared matrix element against the exact tree-level value at 10⁶ held-out phase-space points, relative error, 99th percentile
  goal: ≤ 1%
- metric: Total cross section from the emulator-weighted sample against the exact sample, relative difference
  goal: ≤ 0.5%
- metric: Time per phase-space point for a 2 → 7 QCD process, one 64-core CPU node, single thread, against the exact tree-level calculation
  goal: ≤ 0.1× exact time
compute: Training on a few million exact matrix elements. Evaluation is fast once trained.
starting_points:
- name: MadGraph5_aMC@NLO
  url: https://launchpad.net/mg5amcnlo
  note: Generator that computes the exact tree-level matrix elements used in training.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The squared matrix element is the quantity that sets the probability of each configuration of outgoing particles in a collision. For processes with many jets, the exact tree-level value is costly, and it is evaluated at every phase-space point of a generation run. Its behaviour is smooth in most of the phase space, with sharp peaks at soft and collinear configurations, which need care.

An emulator can learn the matrix element on a set of kinematic points, and it can be used in place of the exact value for the weight. Errors in the peaks are the main risk, and an emulator that is accurate on average can still bias the total rate if the peaks are wrong.

The ask is an emulator for a 2 → 7 QCD process that reproduces the exact squared matrix element at held-out points, and that gives a cross section within the stated limit at a fraction of the exact cost.

## Why it matters

Many-jet samples are needed for background estimates in searches and for studies of QCD radiation. Cheaper matrix elements would let groups generate these samples with more events.

## The benchmark

Status: **needed**.

The reference is the exact tree-level squared matrix element for a 2 → 7 QCD process, computed with an established generator at fixed scales. The held-out part is a set of phase-space points from a region not used in training, chosen after the emulator is frozen, including soft and collinear configurations. The harness compares predicted and exact values, checks the cross section of a weighted sample, and times evaluation on one core of a 64-core CPU node.

## What exists today

Emulators for tree-level and loop matrix elements have been studied for several processes, with good accuracy in the bulk. Peaks in the soft and collinear regions are the main difficulty. Exact tree-level evaluation through recursion is already fast, so the gain of an emulator is smaller than for loop amplitudes, and the cost-benefit depends on the process.

## Where to start

Train an emulator on the exact matrix elements for a 2 → 4 QCD process, using points sampled in a fixed region. Measure the error at the peaks and in the bulk. Add a term that encodes the peaks, and check the total cross section of a weighted sample. Then move to 2 → 7 and the held-out region.

## What counts

The emulator meets the target when its matrix elements and cross section match the held-out exact values within the stated limits, and the speed is met. Partial credit goes to an accurate emulator for one 2 → 4 process, and to a measured error at the soft and collinear peaks.
