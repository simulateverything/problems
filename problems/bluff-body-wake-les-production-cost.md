---
id: bluff-body-wake-les-production-cost
title: A cheap way to resolve bluff-body wakes at engineering Reynolds numbers
short: A turbulence model that predicts the unsteady wake behind a blunt body, such as a truck, at a cost engineers can afford.
field: fluids
tags:
- les
- wake
- bluff-body
- drag
- aerodynamics
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: Vehicle designers could test drag and wake changes on a body shape overnight, rather than booking large clusters for days of runs per design.
target:
- metric: Time-averaged drag coefficient and Strouhal number for a simplified car-like bluff body (such as the Ahmed body), against published wind-tunnel data
  goal: drag within 3%, Strouhal number within 5%
- metric: Wake velocity deficit at two body widths downstream, against measured data
  goal: ≤ 10% RMS error
- metric: Wall time for a 10^8-cell transient run covering 10 convective time units, one 128-core CPU node
  goal: ≤ 72 h
compute: A cluster-scale problem in its current form. A useful attempt needs one 128-core CPU node for several days, with each design variant needing its own transient run.
starting_points:
- name: OpenFOAM
  url: https://www.openfoam.com
  note: An open CFD code that runs transient LES and hybrid cases on unstructured meshes, a practical test platform.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The drag of a road vehicle, a truck or a train is set largely by its wake. The wake is an unsteady region of swirling, low-pressure air behind the body, and its size and shape decide how much energy the vehicle loses. To predict drag well, a simulation has to capture the wake's large, slow-changing structures.

Fully resolved large-eddy simulation of a full vehicle can do this, but it runs on large clusters and takes days of wall time for each design. Hybrid models are faster, but they can smooth out the unsteady wake that controls the drag, and the error can be large.

The task is to build a turbulence approach that captures the time-averaged drag and the wake structure of a simplified bluff body at engineering Reynolds numbers. It must do this within a cost a design team can afford on one node.

## Why it matters

Vehicle aerodynamicists and freight-fleet engineers would use it to compare shapes early. On day one they could rank candidate designs by drag, saving full-cluster runs for the final few.

## The benchmark

Status: **needed**.

Reference data come from published wind-tunnel measurements of a simplified bluff body. One body configuration and one Reynolds number are held out, and the benchmark keepers run them after the code is frozen. The harness reports drag and Strouhal error, and wake-deficit error at the two-width station. Speed is measured on one 128-core CPU node for a 10^8-cell transient run.

## What exists today

Wall-resolved large-eddy simulation of car-like bodies is done on large clusters and can take days per design. Hybrid models are cheaper but can miss the unsteady wake that sets drag. Open codes can run these cases, but the cost of routine design studies is still high, and no cheap method is accepted across a range of shapes.

## Where to start

Set up the simplified bluff-body case in OpenFOAM with a standard hybrid model as the baseline. Measure drag and wake deficit against the training configuration. Then try a more resolved approach on a coarser mesh, such as a dynamic subgrid treatment or a wake-aware hybrid switch, and check its cost. Keep one configuration held out for the final comparison.

## What counts

Meeting the drag, Strouhal and wake targets on the held-out configuration within the cost limit counts as full success. Partial credit goes to a method that matches drag on the training body at under a tenth of the full-LES cost, or one that captures the wake shape correctly.
