---
id: ballistic-diffusive-gate-heat-solver
title: Ballistic-diffusive heat solver for transistor gates
short: A solver for heat flow in the tiny gate region of a transistor, where some heat carriers travel without scattering.
field: electronics
tags:
- ballistic transport
- phonon mean free path
- nanoscale heat
- transistor gate
- multiscale
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Designers could predict the peak temperature in a transistor gate for a new geometry, which current rules of thumb often miss.
target:
- metric: Peak temperature rise in a 20 nm gate stripe, relative error vs full phonon Boltzmann reference with the same inputs
  goal: ≤ 5 %
- metric: Gate temperature error vs measured thermoreflectance maps from published experiments, two device types
  goal: ≤ 10 %
- metric: Wall time for a 50-geometry sweep, one H100 GPU
  goal: ≤ 30 min
compute: One GPU for the phonon-spectrum part and a CPU for the diffusion part. Inputs come from a phonon code, run once per material.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Provides the phonon inputs per material.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The gate of a transistor is a few tens of nanometres wide, and it is one of the hottest small regions of the device. Heat there is carried by phonons, and the longest-travelling phonons cross the gate without scattering. Ordinary heat-flow equations miss this and can underestimate the peak temperature.

The full phonon Boltzmann equation captures the effect, but it is too slow to run for every design. A common shortcut mixes a ballistic term for long-range phonons with a diffusive term for the rest. The shortcut needs a correct split between the two, which depends on the phonon mean free path spectrum.

The task is an open, fast ballistic-diffusive solver, tuned against full phonon solutions and measured temperature maps, that handles gates and fins of realistic shape.

## Why it matters

Transistor thermal engineers and device researchers use these estimates to set gate-level heat budgets and layout rules. On day one a team could test several gate and fin shapes in a morning and flag the geometries that need a full phonon solve.

## The benchmark

Status: **needed**.

The reference is a full phonon Boltzmann solution for the same gate geometry and material inputs, computed with a published code. Measured temperature maps from published thermoreflectance experiments give a second test. A held-out set of geometries, fixed before the solver is frozen, measures generalisation. Speed is timed on one H100 GPU for 50 geometries. Each result lists the phonon input and the geometry definition.

## What exists today

Full phonon solvers handle gate heating accurately but are slow for design loops. Ballistic-diffusive models appear in the research literature and are used in studies, but few are released as open, general-purpose code that handles realistic gate and fin shapes. The physics is understood and the shortcut is well known; a reliable open implementation is harder to find.

## Where to start

Start from a single gate stripe with a known full-phonon answer. Implement the diffusive term first, then add the ballistic correction and fit its split to the reference. Test on a second material before fitting any further parameter. Move to fin geometry, and keep fitted parameters separate from physical inputs. Compare against the measured temperature maps only after the reference checks pass. Document each fitted constant.

## What counts

A solution meets the target when it matches the full-phonon reference on held-out gates and the measured maps within the error bounds, and runs the sweep in time. Partial credit for a working stripe model and for an honest error bound on fins.
