---
id: ddd-coupled-to-finite-elements-with-surfaces
title: Dislocation dynamics coupled to finite elements with free surfaces
short: A way to combine dislocation simulation with a stress solver, so that dislocations feel the stress from nearby free surfaces.
field: mechanics
tags:
- discrete dislocation dynamics
- finite elements
- image stress
- free surface
- coupling
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Thin-film and micro-pillar studies could be simulated with the true surface effects, so that the size dependence of strength is predicted rather than fitted.
target:
- metric: Image stress at a free surface against analytic solutions for 20 dislocation positions in an isotropic body, relative error
  goal: ≤ 2 %
- metric: Flow stress of a 0.5 µm micro-pillar against experimental compression data for a copper-like metal, relative error
  goal: ≤ 15 %
- metric: Wall time for a 0.5 µm pillar to 3 % strain, one 64-core CPU node
  goal: ≤ 48 h
compute: Development needs a finite element solver and a DDD code on a CPU cluster. Full pillar runs take a few days on one node per case.
starting_points:
- name: FEniCS
  url: https://fenicsproject.org
  note: An open finite element framework that can be used to build the stress solver and test the coupling.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Dislocation simulations usually assume an infinite crystal. Real samples have free surfaces, such as the outer faces of a micro-pillar or a thin film. A dislocation near a free surface feels an extra stress called the image stress, which can attract it to the surface or repel it. This matters most at small sizes, where surface effects control the strength.

Coupling DDD to a finite element solver is the usual answer. The solver gives the stress field of a finite body, and the dislocations feel its effects. The difficulty is that the coupling must be fast enough for many time steps, and that the solver must resolve the stress near each moving line without making the mesh too fine.

The task is to build a coupled code that handles free surfaces correctly. It must reproduce analytic image stresses in simple geometries and predict the flow stress of micro-pillars that have been tested in experiments.

## Why it matters

Micro-mechanics researchers use these codes to interpret pillar and thin-film tests. A coupled tool lets them tell apart surface effects from bulk hardening before they design new tests.

## The benchmark

Status: **needed**.

Image stresses are checked against analytic solutions for simple geometries at 20 dislocation positions. Flow stress is compared with published compression data for micro-pillars of a copper-like metal at several sizes, with 2 sizes held out from calibration. Experimental data must be fixed before the simulations are compared.

The harness reports the image-stress error, the pillar flow-stress error and the wall time for a 0.5 µm pillar on a 64-core CPU node.

## What exists today

Some DDD codes handle free surfaces with image-stress corrections for simple geometries. Full coupling to finite element solvers exists in a few research codes, but it is slow and often limited to small volumes. Studies of micro-pillars with DDD usually calibrate to one size and do not check the others.

## Where to start

Start by coupling a single straight dislocation to a finite element model of a half-space, and check the image stress against the analytic solution. Then add a second dislocation and a free boundary with curved geometry. Build a mesh-refinement strategy near the lines. After that, simulate a small pillar with a fixed loading rate, and compare with one measured size. Only then include the held-out sizes in the comparison.

## What counts

A code that meets all three targets counts as a full solution. Partial credit is given for a coupled code that meets the image-stress target on simple geometries, or that meets the pillar flow-stress target on one held-out size.
