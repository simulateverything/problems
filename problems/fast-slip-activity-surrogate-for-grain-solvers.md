---
id: fast-slip-activity-surrogate-for-grain-solvers
title: Surrogate for slip activity in grain-scale solvers
short: A learned shortcut that predicts which slip systems switch on inside each grain, so large grain simulations run faster.
field: mechanics
tags:
- crystal plasticity
- surrogate model
- slip systems
- machine learning
- polycrystal
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Grain-scale solvers could handle polycrystals with far more grains, so that texture and strength predictions cover a whole sheet.
target:
- metric: Slip activity per slip system against full-field solver output on 50 held-out grain-orientation sets, mean absolute error
  goal: ≤ 5 % of the total slip rate
- metric: Stress-strain curve against full-field reference for 10 held-out polycrystals, relative error
  goal: ≤ 3 %
- metric: Speed-up over the full-field solver for a 10⁵-grain polycrystal, one 64-core CPU node
  goal: ≥ 10 times faster
compute: Training data come from a few thousand full-field runs on a CPU cluster. The fitted surrogate runs on a single CPU node.
starting_points:
- name: DAMASK
  url: https://damask.mpie.de
  note: A full-field solver that can generate the training and reference data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a crystal plasticity simulation, each grain has many slip systems, which are the crystal planes and directions along which it can shear. At each step, the solver must work out how much each system slips. This is the most costly part of the calculation, and it repeats for every grain at every step.

A shortcut could replace this with a learned rule. It would take the orientation, the local stress and the state of each grain, and predict the slip on each system. The danger is that small errors build up over many steps, and the surrogate can drift into a state the solver never saw.

The task is a surrogate that predicts slip activity for grains in a polycrystal, and that keeps the stress-strain curve of a full-field run. It must work for orientations and loading paths that were not in its training data.

## Why it matters

Engineers who predict sheet forming and texture need many grain-scale runs. A faster slip model lets them use grain-level detail in forming studies that now rely on simple averaged models.

## The benchmark

Status: **needed**.

Training and reference data come from a full-field solver on random polycrystals under several loading paths. Hold out 50 grain-orientation sets and 10 polycrystals as a blind set, with their solver outputs fixed before the surrogate is trained.

The harness compares slip activity and stress-strain curves with the held-out solver outputs, and measures the speed-up on a 64-core CPU node for a 10⁵-grain polycrystal.

## What exists today

Reduced-order and fitted models are used in some polycrystal codes to speed up slip calculations, usually for a single material and loading type. Machine learned slip rules have been tested on small datasets. Their accuracy over long loading paths and for new textures is not well established.

## Where to start

Start with one fcc metal and generate full-field runs for random orientations under uniaxial loading. Train a small model that maps orientation and local stress to the slip rate on each system. Check it on held-out orientations, then run a few full polycrystals with the surrogate in place of the solver. Compare the stress-strain curves and add a check for drift over long loading paths.

## What counts

A surrogate that meets all three targets counts as a full solution. Partial credit is given for a surrogate that meets the slip-activity target on held-out orientations for one metal, or that meets the stress-strain target on held-out polycrystals while giving a measurable speed-up.
