---
id: lambda-window-plan-optimiser
title: Fewer simulation windows for the same free energy accuracy
short: A method that chooses where to place the simulation windows in an alchemical calculation, so the same accuracy needs fewer simulations.
field: biology
tags:
- alchemical free energy
- lambda schedule
- sampling efficiency
- optimisation
- molecular dynamics
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Alchemical campaigns could run on smaller budgets, so more ligands per project could get a free energy estimate.
target:
- metric: Number of lambda windows needed to reach the reference free energy within 0.3 kcal/mol, 30 held-out transformations, vs a uniform schedule
  goal: ≥ 25% fewer windows
- metric: Free energy error vs a dense reference schedule, same transformations
  goal: ≤ 0.3 kcal/mol
- metric: Time to choose the schedule for one transformation, one 8-core CPU node
  goal: ≤ 10 min
compute: Pilot runs on a few GPUs, followed by optimisation on a CPU node. A single project's pilot costs tens of GPU-hours.
starting_points:
- name: OpenFE
  url: https://github.com/OpenFreeEnergy/openfe
  note: Alchemical workflows where a schedule optimiser would sit.
- name: pymbar
  url: https://github.com/choderalab/pymbar
  note: Overlap and error estimators that guide where windows should go.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An alchemical calculation changes a ligand step by step, with each step simulated separately. The steps are called windows, and their settings are called the lambda schedule. Using too few windows gives large errors, and using too many wastes computing time. Most projects use a schedule that is evenly spaced, even though the free energy changes unevenly along the path.

The difficulty is that the best schedule depends on the transformation. A short pilot can give a rough map, but a map that is too coarse may place windows poorly, and a map that is too fine costs as much as the calculation itself.

The task is to build an open optimiser that chooses window positions from a short pilot, and that cuts the number of windows needed for a given accuracy without making the error worse.

## Why it matters

Teams that run free energy calculations for many transformations on a fixed budget. They use it on day one to plan a campaign, so that more of the budget goes to the ligands that matter.

## The benchmark

Status: **needed**.

Use a set of transformations with dense reference schedules, held out from the optimiser's development. Run a uniform schedule and the optimised schedule with the same total sampling budget, and compare the free energy error against the dense reference. Report the window counts needed for each target accuracy, and time the schedule choice on one CPU node.

## What exists today

Most workflows use evenly spaced or hand-chosen windows, and some use adaptive methods that move windows during the run. Adaptive methods are powerful but complicate the set-up. Open optimisers that choose a fixed schedule from a pilot, and report savings across many transformations, are fewer.

## Where to start

Run a short pilot on each transformation and measure the overlap between neighbouring windows. Use the overlap and the variance of the energy changes to set the spacing, placing more windows where the change is steep. Test the rule on held-out transformations against a dense reference. Record the total sampling used for each schedule, so the comparison is fair.

## What counts

Meeting all targets earns full credit. Partial credit goes to a method that meets the error target with at least 15% fewer windows, even if the 25% target is missed.
