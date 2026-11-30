---
id: slot-die-coating-thickness-surrogate
title: Fast surrogate for wet film thickness in slot-die coating
short: A fast model that predicts how even a wet battery coating is across its width when it leaves a slot-die coater.
field: energy
tags:
- slot-die coating
- surrogate model
- free surface flow
- battery electrodes
- thickness
difficulty: 26
benchmark: needed
status: open
reviewed: false
unlocks: Process engineers could set die gaps and flow rates in seconds, using a surrogate that stands in for a full free-surface simulation.
target:
- metric: Wet film thickness across the coating width, compared with a free-surface CFD reference on 100 held-out die and flow settings; mean relative error
  goal: ≤ 2%
- metric: Fraction of held-out settings where the error is within 2%
  goal: ≥ 95%
- metric: Prediction time for one die setting, one laptop CPU
  goal: ≤ 1 s
compute: A few CPU-weeks to build reference runs and fit the surrogate. Each CFD reference run takes a few hours on a multi-core node.
starting_points:
- name: OpenFOAM
  url: https://openfoam.org
  note: Open finite-volume code that can produce free-surface reference solutions.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In slot-die coating, a thin sheet of wet slurry is pushed out of a narrow slot onto a moving foil. If the film is not even across its width, the battery electrode will have uneven loading, and the cell will age and perform unevenly. The thickness depends on the die gap, the flow rate, the foil speed and the slurry's flow properties. A full free-surface flow simulation gives an accurate answer but takes too long to use during setup.

The problem is to build a surrogate that takes these settings and returns the wet film thickness across the coating width, reproducing the full simulation to a small error. It must work for the range of die geometries and slurry rheologies used in practice.

A working tool would let an engineer tune a coater on a laptop while the line is being set up.

## Why it matters

Coating engineers adjust die gap and flow settings during commissioning and for each new slurry. On day one, an engineer would scan a grid of settings in the surrogate and pick the setting with the most uniform film before opening the line.

## The benchmark

Status: **needed**.

Reference profiles come from a free-surface computational fluid dynamics model with fixed open numerical settings, run on 100 die and flow settings chosen and kept by the benchmark keepers. These 100 settings form a blind set, hidden by the benchmark keepers and never used to fit the surrogate. The harness reports the thickness error across the width on this set and measures prediction time on one laptop CPU.

## What exists today

Slot-die flows have been studied with lubrication theory and with full free-surface simulation. Lubrication models are fast and accurate in simple limits but fail near the die edges. Full simulations are accurate but slow for design. Surrogates for coating flows exist in other industries, and their use for battery slurries is limited.

## Where to start

Begin with a lubrication-style model for the flow inside the die and the film, and check it against a few full simulations near the die edges. Use a small regression model to correct the remaining error, trained on the reference runs. Choose the settings for the reference runs with a space-filling design, so that the surrogate sees the whole range. Report which regions still have large errors.

## What counts

A submission meets the target if the error and coverage lines are met on the held-out settings. Partial credit goes to a lubrication-based model that meets the error line on the center of the range only, and to a validated correction that others can apply to a new die geometry.
