---
id: phonon-to-fourier-multiscale-finfet
title: Multiscale phonon-to-continuum coupling for FinFETs
short: A method that joins a detailed phonon model in the hottest part of a fin transistor to a fast heat solver for the rest of the chip.
field: electronics
tags:
- multiscale
- finfet
- phonon
- heat flow
- coupling
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Designers could trust a whole-chip thermal map near the fins, which coarse models cannot give with confidence.
target:
- metric: Fin channel temperature on a 3D fin geometry, relative error vs full phonon Boltzmann reference
  goal: ≤ 5 %
- metric: Whole-die temperature map on a held-out layout, mean absolute error vs fine-mesh reference
  goal: ≤ 2 % of peak rise
- metric: Wall time for one die-scale run, one H100 GPU
  goal: ≤ 1 h
compute: One GPU for the phonon region and a CPU node for the die-scale solve. A reference run for one fin can take days.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Provides the phonon inputs for the fin material.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A FinFET has a thin silicon fin where most of the heat is made. Near the fin, heat moves in a way that continuum models do not capture. Further away the chip is large, and simple heat equations work well. The two regions meet at an interface, and the answer depends on how they are joined.

Coupling a phonon model with a continuum model is a known idea, but the join is hard. Errors at the interface spread into the whole die. Mismatched length and time scales can make the coupled solution unstable, and few methods are checked against full references for real fin geometries.

The task is to build an open coupled solver. It takes a detailed phonon region, a continuum die solve and a documented join rule, and it must match full-resolution references on held-out layouts.

## Why it matters

Thermal and device engineers at foundries and chip designers would use it to check fin heating and die temperature together. On day one they could find the layouts where local fin heating changes the die-level hot spot.

## The benchmark

Status: **needed**.

Full phonon solutions for a single fin serve as the local reference. Whole-die references come from a fine-mesh continuum solve on a smaller test die, with the full phonon model applied throughout. A held-out layout set, fixed before the code is frozen, tests generalisation. Timing is on one H100 GPU for one die. Each result reports the coupling settings and the mesh.

## What exists today

Phonon and continuum solvers are open for simple geometries. Multiscale coupling is an active research topic and several approaches exist, but few are packaged as open tools with reference checks on fin layouts. Coarse thermal models are used in practice and are fast, but they can misplace the hot spot near fins. The pieces exist; a validated coupled tool does not.

## Where to start

Start with a 2D test that has a known phonon solution in one region and a continuum solution elsewhere. Make the join conserve energy before adding detail. Next, move to a single 3D fin and compare with the full phonon reference. Only then build the die-scale run. Track the interface error as a separate output. Keep a fixed rule for the join so results can be repeated.

## What counts

A solution meets the target when the fin and die errors on held-out layouts are within limits and the die run finishes in time. Partial credit for an energy-conserving 2D coupling and for a correct single-fin result.
