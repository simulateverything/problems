---
id: multi-strap-icrf-antenna-coupling-model
title: Fast coupling model for multi-strap ICRF antenna arrays
short: A quick model of how well a radio-frequency heating antenna array sends its power into a fusion plasma, for each choice of phasing and density.
field: plasma
tags:
- icrf
- antenna
- coupling
- heating
- reduced model
difficulty: 34
benchmark: needed
status: open
reviewed: false
unlocks: Antenna phasing and power sharing could be chosen by calculation for each plasma, not by a manual search on the machine.
target:
- metric: Coupled power fraction vs a full-wave antenna code on held-out plasma and phasing cases, absolute error
  goal: ≤ 0.05
- metric: Optimal phasing choice vs the full-wave code, held-out cases, fraction of cases where the choice matches within 5 % power
  goal: ≥ 85 %
- metric: Time per phasing scan of one antenna, one laptop CPU
  goal: ≤ 10 s
compute: A laptop CPU for the model. Reference coupling results come from full-wave antenna codes run on a workstation.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An ICRF heating antenna is a set of straps, each driven with a chosen phase and power. The waves they launch must couple into the plasma edge to be useful. How much power couples depends on the density at the edge, the strap phasing and the magnetic field. Poor coupling wastes power and can heat the antenna and the wall.

A full-wave antenna code captures the coupling, including the mutual effects between straps. It is accurate, but each phasing scan takes time, and the density at the edge changes during a discharge. Operators often tune the phasing by hand, which can miss the best setting.

The problem asks for a fast coupling model for a multi-strap antenna that predicts the coupled power and the best phasing across plasma conditions, and matches a full-wave code on held-out cases.

## Why it matters

Heating teams choose phasing and power for every discharge. On day one, an operator could find a better phasing for the planned density in minutes, and avoid a loss of coupling during the shot.

## The benchmark

Status: **needed**.

The reference is coupled power fractions and optimal phasings from a full-wave antenna code for a set of plasma densities and phasing settings. The held-out plasma and phasing cases are generated after the model is frozen. The harness compares coupled power and the phasing choice on that set, and times one phasing scan on one laptop CPU.

## What exists today

Full-wave antenna codes and simpler circuit-based coupling models are used in antenna design and operations. Full-wave codes are accurate and slow for scans. The simpler models often ignore the mutual effects between straps, which matter when the straps are close together.

## Where to start

Start with a single strap and a simple edge density profile, and reproduce the coupled power from the full-wave code. Add the mutual coupling between straps and check the phasing scan. Test the choice of phasing on the held-out cases. Report the density range where the model's phasing choice differs from the full-wave code, and by how much the power differs there.

## What counts

A model that meets the power, phasing choice and timing targets on the held-out cases meets the problem. Partial credit goes to a model that matches the coupled power for one strap, or one that matches the optimal phasing on a single density.
