---
id: variable-prandtl-turbulent-heat-closure
title: A turbulent heat transfer model that works across fluids
short: A model of how turbulence carries heat through a fluid, tested on channels, impinging jets and fluids with very different heat behaviour.
field: fluids
tags:
- rans
- heat-transfer
- turbulence
- prandtl
- closure
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Cooling and heat-exchanger designers could predict heat transfer for liquid metals, oils and gases with one model, instead of rebuilding wall functions for each fluid.
target:
- metric: Nusselt number and mean temperature profile in turbulent channel flow, against published DNS data for Prandtl numbers from 0.71 to 7
  goal: ≤ 5% error in Nusselt number
- metric: Heat transfer distribution from an impinging jet onto a flat plate, against measured Nusselt number data
  goal: ≤ 10% RMS error over the plate
- metric: Wall time for a steady 2D heat-transfer case of 10^5 cells, one 8-core CPU node
  goal: ≤ 3 min
compute: A few weeks on a laptop or one 8-core CPU node. Test cases are steady and quick to run.
starting_points:
- name: OpenFOAM
  url: https://www.openfoam.com
  note: An open CFD code with heat transfer and RANS models, suitable for adding a variable turbulent Prandtl number.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Heat moves through turbulent flows by two routes. Molecules carry it, and eddies carry it. Engineers model the eddy part with a turbulent Prandtl number, the ratio of how fast eddies move momentum to how fast they move heat. Many codes fix this ratio near 0.85 and rely on simple wall functions to finish the job.

That shortcut works reasonably for air. It drifts for liquid metals, which conduct heat very well, and for very viscous oils, which conduct it poorly. In those fluids the true ratio changes across the flow, and a fixed value gives wrong wall heat fluxes.

The task is to build a turbulent heat closure in which the ratio, or its equivalent, responds to the local flow. It should work across a wide range of molecular Prandtl numbers, and it should predict wall heat transfer on a flow it was not fitted to.

## Why it matters

Designers of nuclear and liquid-metal cooling loops, heat exchangers and electronics cold plates use heat-transfer predictions to size equipment and set safety margins. A model that works across fluids would let them screen designs without a separate calibration for each coolant.

## The benchmark

Status: **needed**.

Reference data come from published direct numerical simulations of channel flow at several molecular Prandtl numbers, and from measured heat-transfer data on impinging jets. One Prandtl number and one jet geometry are held out. The benchmark keeps those cases blind and runs them only after the model is frozen. The harness reports Nusselt-number error and profile error. Speed is measured on one 8-core CPU node.

## What exists today

Most RANS codes use a fixed turbulent Prandtl number near 0.85 with simple wall functions. This is adequate for air and water but drifts for liquid metals and very viscous fluids. Several variable-ratio formulations exist, but they are not standard in open codes and are rarely tested across the full Prandtl range.

## Where to start

Begin with the fixed-ratio model in OpenFOAM as the baseline. Add a correction for the turbulent Prandtl number that depends on a local turbulence quantity, and fit its constants on channel-flow data at two Prandtl numbers. Test on the other Prandtl numbers and on the impinging jet, and keep the held-out cases out of the fit.

## What counts

Meeting the channel Nusselt target and the impinging-jet target on the blind cases counts as full success. Partial credit goes to a model that fixes liquid-metal channel flow, or one that beats the fixed-ratio baseline on the jet.
