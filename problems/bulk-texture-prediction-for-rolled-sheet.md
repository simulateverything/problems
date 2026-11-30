---
id: bulk-texture-prediction-for-rolled-sheet
title: Full-field texture prediction for a rolled metal sheet
short: A simulation that predicts the crystal orientation pattern of a metal sheet after a full sequence of rolling passes.
field: mechanics
tags:
- texture
- rolling
- crystal plasticity
- sheet metal
- full-field simulation
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Sheet makers could tune their rolling schedule on screen, cutting trial rolls and the scrap that comes with them.
target:
- metric: Texture index and main texture components against measured EBSD textures after 4 rolling passes, held-out schedule, absolute error
  goal: ≤ 5 % in texture index, ≤ 5° in component position
- metric: Earing profile of a deep-drawn cup against measured profile, held-out sheet, mean absolute error
  goal: ≤ 0.2 mm
- metric: Wall time for one full 4-pass rolling schedule, one 128-core CPU node
  goal: ≤ 14 days
compute: A single full rolling schedule needs several thousand CPU-core-days with a full-field model. Calibration and validation together need a cluster for about a year of compute in total.
starting_points:
- name: DAMASK
  url: https://damask.mpie.de
  note: A full-field crystal plasticity solver that can be coupled to a rolling model, with examples for texture evolution.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Sheet metal is made by rolling a slab many times. Each pass changes the orientation of the grains, and this sets the texture, meaning the preferred pattern of grain orientations. Texture controls how the sheet later stretches and bends, and so whether it forms well into a car part or a can.

In practice, makers predict texture with simple averaged models, or they test many schedules on real mills. Averaged models miss how individual grains rotate and how neighbours constrain them. Full-field simulation can capture this, but it has not been run over a full rolling schedule with enough grains to match measured textures.

The task is a full-field simulation of a complete rolling schedule. It must follow many grains through several passes, output the texture and the earing profile, and match measured textures on a schedule that was not used in calibration.

## Why it matters

Sheet makers and forming engineers use texture to decide rolling schedules and to predict earing in deep-drawn parts. A reliable simulation would let them choose a schedule with fewer physical trials.

## The benchmark

Status: **needed**.

Reference data are electron backscatter diffraction textures and cup-earing profiles from a mill-scale rolled aluminium sheet, measured after each pass. Hold out one full schedule and one sheet from calibration, and fix the measurements before the simulation is compared with them.

The harness compares texture indices and components, and the earing profile, with the held-out measurements, and times one full schedule on a 128-core CPU node.

## What exists today

Taylor-type and viscoplastic self-consistent models predict texture trends for rolling well, but they ignore grain interaction and need fitting for each alloy. Full-field simulations of single passes exist. Few have run multi-pass schedules with enough grains, and matches with measured earing are usually qualitative.

## Where to start

Start with one pass of rolling on a small synthetic grain set, and compare the texture with a Taylor-type model. Then extend to two passes, using measured textures from the same alloy as the reference. Add more grains and passes as the timing allows. Hold out one full schedule for the final comparison, and report the texture and earing errors separately.

## What counts

A simulation that meets all three targets counts as a full solution. Partial credit is given for a model that matches the measured texture after two passes within the stated error, or that predicts the earing profile of one held-out sheet to within the stated error.
