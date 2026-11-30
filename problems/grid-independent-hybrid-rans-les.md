---
id: grid-independent-hybrid-rans-les
title: A hybrid RANS-LES switch that does not depend on the grid
short: A way to combine cheap averaged turbulence modelling and detailed simulation in one run, giving similar answers on coarse and fine meshes.
field: fluids
tags:
- hybrid-rans-les
- detached-eddy
- turbulence
- separation
- mesh
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Aerodynamic and building-wind engineers could run one hybrid model across a design study, trusting that a mesh change does not move the separation point.
target:
- metric: Mean pressure and reattachment point on a three-dimensional hill with flow separation, against a published measured dataset
  goal: ≤ 10% error in reattachment point
- metric: Shift in predicted separation point when the mesh is refined by a factor of 2 in each direction, on the same case
  goal: ≤ 2% of the reference length
- metric: Wall time for a 3D case of 10^7 cells, one 64-core CPU node
  goal: ≤ 24 h
compute: A few months of engineering time, with runs of 10^7 cells on one 64-core CPU node. Each mesh-refinement test needs a full set of runs.
starting_points:
- name: SU2
  url: https://su2code.github.io
  note: An open CFD suite that supports RANS and scale-resolving models, a suitable base for testing a new switch.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Full large-eddy simulation resolves the big turbulent eddies directly and is accurate but costly. Full RANS models the whole turbulence field and is cheap but blunt. Hybrid methods use RANS close to walls and LES in separated regions, where the big eddies matter. They are a practical middle path in aircraft, vehicle and building design.

The weak point is the switch. Most hybrids decide where to use LES by comparing a length scale with the local grid spacing. That makes the answer depend on the mesh. A finer grid can move the separation point, and a region near the switch can develop artificial behaviour that looks like real turbulence but is not.

The task is to design a hybrid switch that depends on the flow, not the grid, so that refining the mesh changes the answer only by the amount the physics demands.

## Why it matters

Vehicle and aircraft aerodynamicists and wind engineers use hybrid runs to predict separated flow. On day one they would use a mesh-independent hybrid to compare design variants without redoing the study whenever the mesh is refined.

## The benchmark

Status: **needed**.

Reference data come from a published measured dataset on a three-dimensional hill with separation. One hill geometry or Reynolds number is held out and is run by the benchmark keepers after the code is frozen. The harness reports reattachment error and the change in separation point across a refinement pair. Speed is measured on one 64-core CPU node.

## What exists today

Detached-eddy and delayed detached-eddy style hybrids are widely used in general CFD codes. They switch on grid spacing, so results can move with mesh size, and the zone near the switch can create artificial behaviour. Fixes exist and are used in practice, but none has been shown to be grid-independent across a broad range of separated flows.

## Where to start

Start from a delayed hybrid model in SU2 or OpenFOAM on the hill case. Measure the separation-point shift under mesh refinement to see the baseline error. Then replace the grid-based length scale with a flow-based one, such as a quantity built from the local turbulence and velocity gradients, and repeat the refinement test on a held-out hill geometry.

## What counts

Meeting the reattachment and mesh-shift targets on the hidden geometry counts as full success. Partial credit goes to a switch that lowers the mesh shift below the baseline, or one that matches the reattachment point on the training hill.
