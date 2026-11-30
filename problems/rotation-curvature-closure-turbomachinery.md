---
id: rotation-curvature-closure-turbomachinery
title: A turbulence model that captures rotation and curvature effects
short: A RANS model that handles how spinning and curved flow changes turbulence, a known weak point in turbomachine design.
field: fluids
tags:
- rans
- rotation
- curvature
- turbomachinery
- turbulence
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Compressor and turbine teams could screen blade rows with a model that responds correctly to rotation and curvature, instead of relying on heavy calibration on their own test rigs.
target:
- metric: Mean velocity and turbulence in a rotating channel flow at a stated rotation number, against published DNS data
  goal: ≤ 5% error in the mean profile
- metric: Stage-averaged efficiency of a single-stage axial compressor test case, against measured data
  goal: within 1 percentage point
- metric: Wall time for a steady single-passage run of 5×10^6 cells, one 32-core CPU node
  goal: ≤ 4 h
compute: A few months on one 32-core CPU node for steady single-passage runs. Each design test needs several such runs.
starting_points:
- name: OpenFOAM
  url: https://www.openfoam.com
  note: An open CFD code with RANS models and rotating-frame support, a base for adding a rotation-aware correction.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Turbomachines, such as compressors, turbines and pumps, are built around rotating blades and curved passages. Rotation and streamline curvature change how turbulence is made and destroyed. Standard RANS models do not represent these effects well. They may predict too much or too little mixing, and that feeds into the predicted efficiency and the position of stall.

Corrections for rotation and curvature exist. They usually modify the production terms of the turbulence equations. Some help in one flow and hurt in another, and the results depend on which correction is chosen. Many turbomachinery teams therefore combine several models and calibrate the result against their own rigs.

The task is to build a RANS closure that responds correctly to rotation and curvature across a range of flows, with constants fixed by a training set and not by the target machine.

## Why it matters

Compressor and turbine designers use RANS to set blade shapes and predict efficiency. On day one, a model that handles rotation and curvature lets them screen designs before committing to a rig test.

## The benchmark

Status: **needed**.

Reference data come from published DNS of rotating channel flows and from measured efficiency data for a single-stage compressor test case. One rotation number and the compressor test case are held out. The benchmark keepers run the held-out cases after the code is frozen. The harness reports profile error and efficiency error. Speed is measured on one 32-core CPU node.

## What exists today

Rotation and curvature corrections are built into several widely used models, usually as modified production terms. They help in some flows and hurt in others, and the best choice depends on the geometry. Turbomachinery teams typically combine models and calibrate on their own data, which limits the transfer of results between machines.

## Where to start

Begin with a standard two-equation model in OpenFOAM and reproduce the rotating-channel profiles. Add a rotation and curvature correction to the production term, fitting its constants only on the training rotation numbers. Then run the single-stage compressor test case and compare efficiency with the held-out measurements.

## What counts

Meeting the rotating-channel and efficiency targets on the held-out cases counts as full success. Partial credit goes to a correction that fixes the rotating-channel profiles, or one that predicts the compressor efficiency trend correctly across operating points.
