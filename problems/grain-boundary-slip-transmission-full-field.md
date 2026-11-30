---
id: grain-boundary-slip-transmission-full-field
title: Slip transmission across grain boundaries in full-field simulations
short: A grain-scale model of how dislocation slip passes, or is blocked, when it reaches a boundary between two grains.
field: mechanics
tags:
- slip transmission
- grain boundary
- crystal plasticity
- bicrystal
- full-field
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Metal designers could predict which boundary types strengthen a material and which ones let it fail early, and use that to choose grain structures.
target:
- metric: Slip transmission ratio across a boundary against molecular dynamics or experimental bicrystal data, for 20 held-out boundary types, mean absolute error
  goal: ≤ 0.1
- metric: Flow stress of a 300-grain copper-like polycrystal against experimental compression data, held-out grain size, relative error
  goal: ≤ 10 %
- metric: Wall time for the polycrystal run to 4 % strain, one 64-core CPU node
  goal: ≤ 24 h
compute: Boundary reference data come from atomistic runs on a GPU node over several weeks, or from existing published bicrystal tests. Full polycrystal calibration takes a CPU cluster for several weeks.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Produces the atomistic boundary data that sets the transmission rule.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a slip band meets a grain boundary, the slip can pass into the next grain, or it can pile up and stop. Which happens depends on the boundary's geometry and on how well the slip directions line up across it. The result controls how much a fine-grained metal strengthens, and how early it starts to fail.

Full-field models usually use a simple rule for boundary transmission, or they treat the boundary as perfectly transparent or perfectly blocking. Both choices give the wrong grain-size effect for some alloys. Atomistic and bicrystal experiments give more detail, but their results are hard to carry over to a polycrystal.

The task is a boundary rule for full-field crystal plasticity, fitted to atomistic or experimental bicrystal data. It must predict the transmission ratio for held-out boundary types, and it must give the right grain-size dependence of flow stress in a polycrystal that was not used in calibration.

## Why it matters

Metallurgists who design fine-grained alloys use grain-size strengthening to choose heat treatments. A boundary rule tied to real bicrystal behavior would let them test grain structures before making them.

## The benchmark

Status: **needed**.

Reference data are atomistic or published bicrystal transmission ratios for 20 boundary types, of which 20 are held out. A separate polycrystal test uses measured compression data for one grain size, held out from calibration.

The harness compares the transmission ratios and the polycrystal flow stress with the held-out data, and times the polycrystal run on a 64-core CPU node.

## What exists today

Grain-boundary transmission is often handled by simple Hall-Petch-type rules, and some full-field studies include a boundary criterion for slip. Atomistic data on a few boundaries are published. Fitted rules usually work for one alloy, and their predictions for new boundary types or for other grain sizes are not well tested.

## Where to start

Pick one fcc metal and collect published bicrystal transmission data for a set of boundary types. Build a transmission rule based on the Schmid factors of the two grains and the boundary geometry, and fit it on 15 boundary types. Test it on the other five, then add it to a full-field code for a small polycrystal. Compare with the grain-size dependence of measured compression data.

## What counts

A rule that meets all three targets counts as a full solution. Partial credit is given for a rule that meets the transmission target on held-out boundary types, or for a polycrystal model that matches the held-out flow stress within the stated error.
