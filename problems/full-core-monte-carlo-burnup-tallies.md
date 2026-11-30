---
id: full-core-monte-carlo-burnup-tallies
title: Full-core Monte Carlo burnup with local tallies in hours
short: A method that tracks neutrons and fuel depletion together for a whole reactor core, giving local results for every fuel region in one overnight run.
field: nuclear
tags:
- monte-carlo
- burnup
- full-core
- tallies
- gpu
difficulty: 65
benchmark: needed
status: open
reviewed: false
unlocks: Fuel managers could compute the isotopic makeup and power of every pin at the end of each cycle with a Monte Carlo reference, without relying on simplified models.
target:
- metric: Assembly power and isotopic inventory at end of cycle vs a reference run on 4 fresh full-core models, mean relative error
  goal: ≤ 1 %
- metric: Multiplication factor vs measured end-of-cycle critical boron concentration on a blind set of 6 cycles, absolute error
  goal: ≤ 50 ppm
- metric: Wall time for a full-core burnup over one 18-month cycle, one H100 GPU
  goal: ≤ 12 h
- metric: Statistical uncertainty on pin power after the full run, one H100 GPU
  goal: ≤ 1 % at the 95 % level
compute: Billions of neutron histories at each burnup step, plus depletion for every tallied region. Days on a CPU cluster, hours on a GPU node if optimised.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A Monte Carlo reactor calculation gives accurate answers without simplifying the geometry. Burnup adds time: fuel changes, and so does the neutron balance. Coupling the two for a whole core means running many neutron batches at each step, collecting local results for every fuel region, and depleting each region. The cost is large, so most design teams use faster but less detailed methods. The ask is an open code that does the coupled calculation for a whole core on one GPU, with local tallies for every fuel region, within an overnight run. It must agree with reference runs and with measured end-of-cycle boron concentrations on held-out cycles.

## Why it matters

Fuel and core managers need the power and isotopic makeup of each pin at the end of a cycle. On day one, a manager runs the coupled calculation for a cycle and uses the pin-level results to plan the next loading.

## The benchmark

Status: **needed**.

Reference values come from reference burnup runs on four full-core models, and from measured end-of-cycle critical boron concentrations for past cycles of operating reactors, where the data are published. Six cycles form a blind, held-out set kept by benchmark keepers, and the author does not see their measurements. The harness compares assembly power and inventory on the reference models, and boron on the blind cycles, and times one run on one H100 GPU.

## What exists today

Coupled Monte Carlo burnup has been demonstrated for full cores in research codes, usually on large CPU clusters, and at reduced detail. Deterministic codes are used for routine design because they are faster. A GPU-based, full-core Monte Carlo burnup with local tallies that runs in one overnight job is not yet a standard tool.

## Where to start

Begin with a two-dimensional fuel assembly and a short burnup of one year, coupling the Monte Carlo transport to a simple depletion chain. Check the isotopic inventory against a reference. Extend to a three-dimensional assembly and then to a full core model. Add the tally statistics check, and record the run time at each stage.

## What counts

Meeting the target means passing all four lines on the blind cycles and reference models. Partial credit goes to a coupled code that matches the reference assembly powers within 2 % for a single assembly over one cycle, with the statistics recorded.
