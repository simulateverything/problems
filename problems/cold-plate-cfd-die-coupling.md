---
id: cold-plate-cfd-die-coupling
title: Cold-plate fluid flow coupled to die heating
short: A tool that couples coolant flow through a cold plate with the heat of the chip above it, to predict die temperature under liquid cooling.
field: electronics
tags:
- liquid cooling
- cold plate
- cfd
- conjugate heat transfer
- chip
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Accelerator and server designers could compare cold-plate channel designs for a given chip before building test rigs.
target:
- metric: Die temperature rise on held-out channel designs, error vs resolved conjugate CFD reference
  goal: ≤ 3 % of rise
- metric: Pressure drop across the cold plate on held-out designs, error vs reference
  goal: ≤ 5 %
- metric: Wall time for one steady conjugate run, one 32-core CPU node
  goal: ≤ 30 min
compute: One CPU node per steady run. Reference runs with the fluid fully resolved take hours each.
starting_points:
- name: OpenFOAM
  url: https://www.openfoam.org
  note: Open CFD toolkit that handles conjugate heat transfer, for generating references.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Liquid cold plates pull heat from chips by running coolant through channels in a metal plate on top of the die. The die temperature depends on the channel shape, the flow rate and how heat moves through the plate. Engineers must balance cooling against pressure drop.

Full flow simulations resolve the fluid and the solid together. They are accurate but slow, and each new channel design needs a new run. Faster reduced models use correlations for the flow, which can fail for unusual channel shapes.

The task is an open conjugate heat transfer tool that couples flow and die heating. It is checked against resolved references on held-out channel designs, and it runs in under an hour per design.

## Why it matters

Accelerator and server cooling engineers would use it to compare channel designs and pick flow rates. On day one they could shortlist designs and keep the full runs for the final few.

## The benchmark

Status: **needed**.

References are resolved conjugate CFD solutions of the same cold-plate designs, run with a well-tested open solver on a fine mesh. Held-out channel designs, fixed before the tool is frozen, test generalisation. Pressure drops are compared with the same reference. Timing is on one 32-core CPU node for a steady run. Report the mesh and the turbulence model.

## What exists today

Open CFD codes such as OpenFOAM handle conjugate heat transfer, and reduced models are used in industry. Fully resolved runs are accurate but slow for design sweeps. Reduced models are quick but depend on correlations that may not cover new channel shapes. The full physics is available openly; a fast tool checked on varied channel shapes is missing.

## Where to start

Start with a straight channel and check against a published correlation. Next, run one resolved case with OpenFOAM and record the reference. Build a reduced model that matches the reference on the straight channel. Then vary the channel geometry and test the reduced model on held-out shapes. Report where it fails. Keep the mesh settings fixed for all comparisons.

## What counts

A solution meets the target when held-out temperature and pressure errors are within limits and each run fits the time limit. Partial credit for a correct straight-channel reduced model and for matching the reference on a few varied shapes.
