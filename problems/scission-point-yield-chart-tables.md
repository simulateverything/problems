---
id: scission-point-yield-chart-tables
title: A scission-point code for fragment yield tables across the chart
short: A fast statistical model that estimates how a splitting nucleus divides into pieces, producing yield tables for many nuclei in one run.
field: nuclear
tags:
- fission
- scission-point
- yields
- statistical-model
- tables
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Anyone could get fission yield estimates for any heavy nucleus in minutes, filling the gaps in the yield tables that reactor and nucleosynthesis codes depend on.
target:
- metric: Mass-yield peak positions vs measured yields for 30 benchmark nuclei not used in tuning, mean absolute error (mass units)
  goal: ≤ 2 mass units
- metric: Charge-yield distribution vs measured yields for the same 30 nuclei, mean absolute error (charge units)
  goal: ≤ 1 charge unit
- metric: Wall time to produce yield tables for 1000 nuclei, one 64-core CPU node
  goal: ≤ 1 h
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: A few thousand scission configurations per nucleus, each needing one liquid-drop-type energy evaluation. Cheap on a CPU node. No GPU needed.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A statistical scission-point model asks which way a stretched nucleus is most likely to break. It weighs each possible pair of fragments by the energy the two-piece shape would have at the moment of breaking. The result is a mass and charge yield for each split. These models are fast and have been used for decades, but they need fitted parameters. Their charge yields for nuclei far from the measured region can be poor. The ask is an open code that builds yield tables for many nuclei in one run. It should use a documented energy model, reproduce held-out measured yields, and run on a standard CPU node within hours. The tables should come with a clear version number and input record.

## Why it matters

Nuclear data groups and reactor analysts need yield tables for nuclei with no measurements. On day one, a user lists the nuclei of interest, runs the generator, and receives yield tables that go straight into a fuel-cycle or stellar network code.

## The benchmark

Status: **needed**.

Reference data are measured independent and cumulative mass and charge yields for thermal and fast neutron-induced fission of actinides, from public evaluations and the EXFOR database. Thirty nuclei are held back by benchmark keepers and not shown to the author, while the rest may be used for tuning. The harness scores peak positions and charge distributions on the held-out set. It also times a 1000-nucleus run on a 64-core CPU node with the same inputs.

## What exists today

Statistical scission-point models are widely used and fast, and they capture where the mass peaks sit. Their outputs depend on fitted parameters, and charge distributions for nuclei far from measured ones can be off by a wide margin. Public evaluated yield libraries are accurate where data exist but do not cover most of the chart.

## Where to start

Implement the scission-point energy with a published macroscopic-microscopic formula and standard shell corrections. Build the statistics of the scission configurations with Boltzmann weights over a discrete set of fragment pairs. Validate on ten measured actinides, then freeze the parameters. Parallelise over nuclei with one process per core. Publish the input and output formats so that others can rerun the tables, and keep a short log of each parameter choice.

## What counts

Meeting the target means passing all three accuracy and speed lines and the licence line on the held-out set. Partial credit goes to a correct, documented code that meets the mass-peak line alone, or that produces tables for the full list in under a day.
