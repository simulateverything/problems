---
id: neural-operator-grain-stress-fields
title: Learned operator for grain-scale stress fields in polycrystals
short: A learned model that takes a grain map and quickly predicts the stress pattern across all of its grains.
field: mechanics
tags:
- neural operator
- polycrystal
- stress field
- machine learning
- surrogate
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Process designers could check the stress pattern of a grain structure in seconds during early design, instead of waiting for a full solve.
target:
- metric: Stress field error against full-field solver on 100 held-out polycrystals, relative L2 error
  goal: ≤ 5 %
- metric: Error on the peak stress in each grain, against full-field reference, held out, mean absolute error
  goal: ≤ 8 % of the reference peak
- metric: Prediction time for a 10⁵-grain polycrystal, one H100 GPU
  goal: ≤ 1 s
compute: Training data need a few thousand full-field runs on a CPU cluster, about a month of compute in total. Training the operator takes a few GPU-days.
starting_points:
- name: DAMASK
  url: https://damask.mpie.de
  note: A full-field solver that can generate the training pairs of grain maps and stress fields.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A polycrystal's stress pattern depends on each grain's orientation and shape, and on the grains around it. Computing this pattern needs a full-field crystal plasticity solver, which takes hours or days for large grain sets. This is too slow for design studies that try many grain structures.

A learned operator could map the grain map directly to the stress field. Such models are fast once trained, but their errors matter. Errors near grain boundaries can be large, and a model that is accurate on average may still miss the peaks that control cracking.

The task is a learned operator that takes a grain map and predicts the stress field across the polycrystal. It must match full-field solutions on held-out grain structures, including peak stresses, and run in about a second on a single GPU for large polycrystals.

## Why it matters

Engineers designing forged or cast metal parts use grain-scale stress predictions to find risky spots. A fast operator lets them screen many grain structures on the same day.

## The benchmark

Status: **needed**.

Training and test pairs come from a full-field solver run on random polycrystals with several grain sizes and textures, so the reference numbers are the solver's own outputs. Keep 100 polycrystals as a blind set, generated after the operator is frozen, and do not use them for model selection.

The harness compares the stress fields and grain peak stresses with the held-out solver outputs, and times one prediction for a 10⁵-grain polycrystal on one H100 GPU.

## What exists today

Neural networks have been used to map microstructure to effective properties, and a few studies predict local stress fields for small grain sets. Their accuracy at grain boundaries and for large polycrystals is less clear, and most are trained on a single texture and loading path.

## Where to start

Start with 2D polycrystals of a few hundred grains and generate full-field solutions under uniaxial loading. Train an operator on grain maps with a loss that weights the boundary regions more. Check the errors on held-out maps, then test on textures and loading paths it has not seen. Scale to 3D and to larger grain counts only after the 2D errors are within target.

## What counts

An operator that meets all three targets counts as a full solution. Partial credit is given for a 2D operator that meets the field-error target on held-out maps, or for a 3D operator that meets the peak-stress target on one held-out texture.
