---
id: fast-ion-orbit-loss-stellarator
title: Fast-ion loss estimator for optimized stellarators
short: A fast tool that estimates how many fusion alpha particles escape a stellarator field before they heat the plasma.
field: plasma
tags:
- alpha particles
- orbit following
- stellarator
- fast ions
- fusion
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Designers could reject shapes that throw away fusion heat early, and check each candidate in the design loop.
target:
- metric: Loss fraction of fusion alphas vs full orbit-following reference, held-out configurations
  goal: Absolute error ≤ 2 percentage points
- metric: Wall time for one configuration, one H100 GPU
  goal: ≤ 5 min
- metric: Runs the design range of the benchmark suite, pass/fail
  goal: All suite cases run
compute: A full orbit-following run takes hours on a CPU node per configuration. The target estimator should reduce this to minutes on a single GPU.
starting_points:
- name: ESSOS
  url: https://github.com/uwplasma/ESSOS
  note: Open differentiable code for coils and particle orbits in stellarator fields.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Fusion produces alpha particles, which carry energy that should heat the plasma. In a stellarator, some of these fast particles can drift out before they slow down. Every lost alpha is lost heat, and a shape that loses many of them needs a larger, more expensive machine.

The reference answer comes from following each particle along its orbit through the field. That is accurate but slow, because one run tracks many particles over many bounces. The design question needs the answer for many shapes, so a fast estimate is needed.

This problem asks for a tool that estimates the alpha loss fraction for a given stellarator field, accurately enough to rank shapes, and quickly enough to run inside an optimizer.

## Why it matters

Stellarator design teams need to know how much fusion heat a shape keeps. On day one, a team would run the estimator on each candidate boundary and drop the shapes that lose too many alphas before any detailed study.

## The benchmark

Status: **needed**.

Reference data are loss fractions from full orbit-following runs on published stellarator fields, with a known set of particle energies and starting points. Held-out configurations are generated with a fixed seed after the tool is frozen, and each is checked against a full orbit-following run. The suite includes shapes with large field ripple, where losses are hardest to predict.

The harness reports loss error and wall time on one H100 GPU.

## What exists today

Orbit-following codes for stellarators are accurate, and some have been used in design studies. They take hours per configuration on CPUs, which is too slow for a design loop. Fast estimates based on simple guiding-centre models exist, but they can miss losses in strongly shaped fields. Honest status: accurate tools are slow, and fast tools are not reliable across all shapes.

## Where to start

Start from an orbit-following code that runs on a GPU, and add a reduced model that predicts loss from a few field features. Calibrate the model on a training set of configurations with full orbit runs, then test it on held-out shapes. Use the full code only to check the worst cases. Report the error as a function of field ripple so the limits of the estimator are clear.

## What counts

An estimator that meets the error target on held-out configurations, runs in under five minutes on one H100 GPU, and passes the suite meets the goal. Partial credit goes to estimators that meet the error target on the suite but take longer, or that handle only the lower-ripple shapes.
