---
id: multi-pass-rolling-texture-reference-set
title: Predictive full-field model of recrystallisation-driven texture change
short: A grain-scale model that predicts how a metal's crystal pattern changes when it is annealed between deformation steps.
field: mechanics
tags:
- recrystallisation
- texture
- annealing
- grain growth
- full-field
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: Process engineers could predict the final texture of a rolled and annealed sheet, including the effect of changing the annealing temperature.
target:
- metric: Recrystallised volume fraction against measured fractions after annealing, 12 held-out anneal schedules, absolute error
  goal: ≤ 5 percentage points
- metric: Final texture index against measured EBSD textures, held-out alloy, absolute error
  goal: ≤ 5 % of the index
- metric: Wall time for one 500-grain anneal simulation, one 128-core CPU node
  goal: ≤ 7 days
compute: A single simulation of a grain-scale anneal takes days on a CPU cluster. Calibration across several alloys needs a year of compute.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Rolled metals store energy in their grains as dislocations. When they are annealed, new strain-free grains nucleate and grow into the deformed ones, and the crystal pattern changes. This process, called recrystallisation, sets the final texture and grain size of many sheet and wire products.

Models exist for the main steps, but they are usually run as separate tools. Nucleation and growth rules are fitted to one alloy, and they rarely link to the deformation texture that comes before. The result is a texture prediction that can be off by a large margin when the anneal temperature changes.

The task is a full-field model that links deformation texture, nucleation and growth in one simulation. It must reproduce recrystallised fractions and final textures for alloys and anneal schedules that were not used in calibration.

## Why it matters

Sheet and wire producers use annealing schedules to set formability and strength. A linked model would let them change the schedule on screen and keep the texture within specification.

## The benchmark

Status: **needed**.

Reference data are measured recrystallised fractions from electron backscatter diffraction and final textures for several annealing schedules. Hold out 12 schedules and one alloy from calibration, and freeze the measurements before the model is compared with them.

The harness compares recrystallised fractions and final textures with the held-out measurements, and times one 500-grain simulation on a 128-core CPU node.

## What exists today

Empirical Johnson-Mehl-Avrami-type models describe recrystallised fraction well for one alloy and schedule. Full-field approaches to nucleation and growth exist, but they have been run at small grain counts and rarely checked against texture data. Linked deformation and annealing models are rare, and few are open.

## Where to start

Start with a single alloy and a small grain set after one rolling pass. Add a nucleation model, then grain growth, and compare the recrystallised fraction at two anneal temperatures. Link the result to the deformation texture from the earlier step. Test on held-out schedules, and only after that check the final texture on a held-out alloy.

## What counts

A model that meets all three targets counts as a full solution. Partial credit is given for a model that meets the recrystallised fraction target on held-out schedules for one alloy, or that reproduces the final texture within the stated error for one held-out schedule.
