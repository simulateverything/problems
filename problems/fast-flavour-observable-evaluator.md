---
id: fast-flavour-observable-evaluator
title: A fast evaluator for B and K decay observables in model scans
short: Many decay rates depend on a model's parameters, and this tool computes them quickly enough to scan millions of parameter points.
field: particle
tags:
- flavour physics
- b decays
- parameter scan
- branching ratio
- fast evaluation
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Model builders could test a new flavour-violating model against the full set of B and K decay data in a single scan, instead of checking a handful of observables by hand.
target:
- metric: Maximum relative difference from the reference evaluation for 40 flavour observables, on 10⁴ fresh parameter points drawn after the tool is frozen
  goal: ≤ 10⁻⁶
- metric: Wall time for 10⁶ parameter points with all 40 observables, one 64-core CPU node
  goal: ≤ 10 min
- metric: Wall time for the same points on one H100 GPU, using a batched version of the evaluation
  goal: ≤ 1 min
compute: A workstation and a table of the input parameters and their uncertainties. An attempt is a few weeks of engineering and testing.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Flavour physics studies how quarks change from one type to another, through decays of B and K mesons. The Standard Model predicts these decay rates, and new particles can change them by small amounts. Physicists compare the predicted rates with measurements to look for such changes.

Each observable depends on many input parameters, and some of these come from other calculations with their own uncertainties. A model scan changes the new-physics parameters at each point, and each point needs all observables evaluated again. Full evaluations are slow, and many studies end up checking only a few observables for each model.

The task is to build a fast evaluator for a standard set of B and K decay observables, which reproduces the reference evaluation on fresh parameter points and can run very large model scans.

## Why it matters

Flavour theorists and model builders use these observables to test new physics. On day one, a group could enter a model's parameters and check its predictions against all the observables in the set, with the reference evaluation for comparison.

## The benchmark

Status: **needed**.

The reference is the flavio evaluation of the 40 observables on the same input set. Fresh parameter points are drawn after the evaluator is frozen, so the evaluator cannot be tuned to them. The harness reports the largest relative difference from the reference for each observable.

Speed is measured on one 64-core CPU node and on one NVIDIA H100 GPU, for 10⁶ points in the batched case.

## What exists today

flavio is an open and widely used package that computes many flavour observables with theory uncertainties, and it is accurate for a large range of models. It is slower than needed for very large scans. Fast evaluators exist for individual observables, but a general, checked evaluator for a full observable set with the same accuracy as the reference is not common.

## Where to start

Start from flavio and choose a set of about ten observables. Build a test that compares each evaluation with the reference on random points. Then precompute the parts that do not depend on the new-physics parameters, and approximate the rest with an interpolation that you check at each step. Extend to 40 observables, then batch the evaluation for the GPU timing test. Test on points drawn after the evaluator is frozen.

## What counts

A solution meets the target if all observables agree with the reference to 10⁻⁶ and the timing goals are met. Partial credit is given for an evaluator that meets the accuracy goal for a smaller set of observables, with the larger set reported.
