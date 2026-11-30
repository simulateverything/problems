---
id: packaging-multichip-crosstalk-model
title: Crosstalk model for flip-chip multi-chip superconducting modules
short: A model that predicts how signals leak between stacked chips joined by solder bumps and through-silicon vias.
field: quantum-tech
tags:
- superconducting
- multi-chip module
- crosstalk
- flip-chip
- through-silicon via
- s-parameters
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Module designers could place the vias and bumps for a stacked processor and know the crosstalk before the module is built.
target:
- metric: Crosstalk and transmission vs measured S-parameters on held-out modules, error in dB across the qubit band
  goal: ≤ 1 dB
- metric: Predicted resonance frequency shift vs measured shift on held-out modules, absolute error
  goal: ≤ 20 MHz
- metric: Wall time for one module model, one 32-core CPU node
  goal: ≤ 30 min
compute: A module run should fit on one CPU node. Validation needs measured S-parameters on at least several modules and full-wave reference runs.
starting_points:
- name: Palace
  url: https://github.com/awslabs/palace
  note: Open full-wave solver for 3D structures, usable as the reference for module geometry.
- name: Elmer FEM
  url: https://www.elmerfem.org
  note: Open finite-element package that can handle the 3D geometry of stacked parts.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some superconducting processors place two or more chips on top of each other and join them with solder bumps. Signals travel between the layers through vertical connections called through-silicon vias. Each of these connections is a small piece of metal in a stack, and it can couple to the qubits and resonators on both chips. Unwanted coupling between them is a source of crosstalk and can shift resonance frequencies.

Full-wave simulation of the whole module is accurate but slow, because the bumps and vias are small compared with the chip. Simple lumped models are fast but may miss the way the signal spreads between layers.

The open problem is a model that captures the coupling through the module and runs fast enough for a design loop. It should match measured S-parameters on modules that were not used to build it.

## Why it matters

Designers of stacked processors need to know how much signal leaks between layers and how far the frequencies move. A model that predicts this lets them choose via placement and bump spacing before a costly build.

## The benchmark

Status: **needed**.

Reference S-parameters come from measured flip-chip modules with known geometry, taken over the qubit band at cryogenic temperature. The model is calibrated on a set of modules and tested on modules with a different via and bump layout, fixed before the model is run. The harness compares the modelled and measured transmission and crosstalk in dB and the frequency shifts, and reports runtime on a 32-core CPU node. The held-out part is a hidden set kept back by the benchmark keepers, and it is generated after the code is frozen.

## What exists today

Full-wave simulation of a module can give accurate S-parameters and is the usual reference. Lumped models for bumps and vias are quick, and they are used in many design flows, but they are not tested across different module layouts. Commercial packaging tools cover parts of this problem, but they are not open. Accurate predictions for one module family are reported, and a general open model that holds across families is not yet established.

## Where to start

Start with a single bump between two plates, and compare the full-wave result with a lumped circuit. Add vias and a second layer, checking each step against measurements. Build a reduced model from a few full-wave runs using a fitting method that interpolates across via positions. Test on a module family that was not used for fitting, and report where the reduced model fails.

## What counts

Meets the target when the crosstalk, frequency shift and runtime lines are all met on held-out modules. Partial credit is given for a model that meets the crosstalk line on one module family only, or that meets the frequency line but needs more than thirty minutes per module.
