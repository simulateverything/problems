---
id: peierls-stress-surrogate-from-core-model
title: A fast surrogate for the Peierls stress of a dislocation
short: A quick predictor of how much force a dislocation needs to start moving, trained on detailed models of its core.
field: mechanics
tags:
- peierls stress
- dislocation core
- surrogate model
- bcc metals
- peierls-nabarro
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Materials scientists could screen many alloy compositions for the stress needed to move dislocations, and pick candidates for slow testing.
target:
- metric: Peierls stress error against full-core atomistic reference values across 50 held-out compositions and orientations, mean absolute error
  goal: ≤ 15 %
- metric: Time to predict one Peierls stress, one 16-core CPU node
  goal: ≤ 1 s
- metric: 'Coverage: fraction of held-out cases where the surrogate runs without error or extrapolation warning'
  goal: ≥ 95 %
compute: Reference values come from atomistic core calculations on a few thousand cells, each taking minutes to hours on CPU or GPU. The surrogate itself is small and fits on a laptop.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Can run the atomistic core and relaxation calculations needed to make reference data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Peierls stress is the minimum stress needed to move a dislocation through a perfect crystal lattice. It controls how strong a metal is at low temperature, and it is very sensitive to the dislocation core structure and the alloy composition.

The standard route is to compute it with an atomistic model of the core, or with a continuum Peierls-Nabarro model. The atomistic route is accurate but costly, and it has to be repeated for each composition and each crystal orientation. This makes large searches over alloys impractical.

The goal is a surrogate that predicts the Peierls stress from a small set of inputs, such as composition, lattice parameter and slip system. It must reproduce the full-core results on cases it did not see in training, and it must say when it is outside its range.

## Why it matters

Alloy designers and dislocation modelers use Peierls stresses as inputs to plasticity models. A fast estimate lets them rank candidate compositions before a costly test or a detailed simulation.

## The benchmark

Status: **needed**.

Reference values come from atomistic core calculations, with the core energy landscape relaxed in the same way for each case. Hold out 50 compositions and orientations that are chosen before the surrogate is trained, and do not let the surrogate see their values.

The harness compares predictions against the held-out values, counts cases flagged as out of range, and times the prediction on a 16-core CPU node.

## What exists today

Peierls-Nabarro models give a good first estimate for simple metals. Full atomistic cores are accurate for pure metals, but they become unreliable for many elements in alloys because the potentials are often fitted to limited data. A few regression models exist for some bcc metals, but they have only been tested on a small set of compositions.

## Where to start

Begin with a pure bcc metal where the reference is well understood. Build a small set of atomistic core calculations, then fit a regression model on descriptors such as the core-energy-related elastic constants and the lattice parameter. Next add a few alloying elements and test on held-out compositions. Add an uncertainty estimate so the surrogate can flag out-of-range inputs. Check the result against a full core calculation for a few cases not in the training set.

## What counts

A surrogate that meets the error and coverage targets counts as a full solution. Partial credit is given for a pure-metal surrogate that meets the error target, or for one that meets the speed target and flags its own out-of-range cases correctly.
