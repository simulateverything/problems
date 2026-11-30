---
id: foam-flow-porous-media-population-balance
title: Modelling foam pushed through rock to recover oil
short: A computer model of foam moving through porous rock, which is used to help push oil out of underground reservoirs.
field: soft-matter
tags:
- foam
- porous-media
- enhanced-oil-recovery
- population-balance
- two-phase-flow
difficulty: 84
benchmark: needed
status: open
reviewed: false
unlocks: Reservoir engineers could test a foam injection plan on a computer before drilling or injecting, and choose a surfactant and injection rate with fewer field trials.
target:
- metric: Pressure drop and gas mobility during a core flood, against published core-flood measurements for foam in sandstone, relative error
  goal: ≤ 20 %
- metric: Foam generation and collapse fronts against a trusted pore-network model on 30 fresh random networks, relative error on front position
  goal: ≤ 5 % in every case
- metric: Wall time for a 1 m long core simulated over 10 pore volumes of injection, one 64-core CPU node
  goal: ≤ 6 h
compute: A 64-core CPU node for each run, with a few hundred runs for a calibration. Pore-scale checks may need a larger node for short periods.
starting_points:
- name: OpenFOAM
  url: https://openfoam.org
  note: An open toolkit for multiphase porous flow, which could host the continuum model before any foam-specific terms are added.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Foam is sometimes pumped into underground rock to push oil toward a well. The gas bubbles block the flow of gas and make it easier to move the oil. Whether they stay active depends on the surfactant, the rock, the oil and the flow rate. The bubbles can also collapse, which removes the effect. Engineers need to know which conditions keep foam alive, and a wrong guess can waste a whole injection.

The physics combines multiphase flow in rock, population balance of bubbles, and surfactant partitioning. Bubble generation and collapse depend on local pressure and saturation, and they change the flow path. Models are usually calibrated to laboratory core floods, which are small and idealised, and they do not always carry over to a field.

The ask is a reusable, validated model that takes rock and fluid properties and an injection plan, and predicts pressure, gas mobility and foam fronts. It should reproduce published core floods and match a trusted pore-network model on fresh rock networks.

## Why it matters

Reservoir and enhanced-recovery engineers would use it on day one to compare injection plans, pick a surfactant and check the expected oil recovery before committing to a large field test.

## The benchmark

Status: **needed**.

The core-flood check compares pressure drop and gas mobility with published measurements of foam flow in sandstone, using only cases with full public data. The front check uses 30 random pore networks, generated after the model is frozen, solved by a trusted pore-network code. The harness reports the pressure and front-position errors and the wall time on the reference 64-core node. Field data is not used, because it is usually restricted.

## What exists today

Commercial reservoir simulators include empirical foam models, which are fast but are tuned to specific fields. Research pore-network models capture bubble generation at the pore scale, but are slow for full cores. Open, validated foam flow models with public core-flood checks are rare, and transfer from the lab to the field is poorly tested.

## Where to start

Start from a two-phase continuum model with a population balance for bubble size, and an empirical generation-and-collapse law with a few free parameters. Calibrate on a subset of published core floods, and check the resulting fronts against the pore-network reference on fresh networks. Keep the field-scale questions out of scope until the core-scale model passes.

## What counts

A model that meets all three lines earns full credit. Partial credit goes to a core-scale model that matches the pressure data but misses the front test, or to a pore-scale model that is accurate but misses the timing line.
