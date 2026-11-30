---
id: wetland-methane-global-model
title: A global wetland methane model driven by satellite flooding
short: A model that estimates methane from wetlands across the globe, using satellite data on how much land is flooded.
field: climate
tags:
- wetlands
- methane
- land surface
- satellite
- process model
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Methane budgets and climate models could use wetland emissions that respond to flooding and temperature, instead of fixed maps.
target:
- metric: Monthly CH₄ flux at held-out eddy-covariance and chamber sites, correlation with observations
  goal: ≥ 0.7
- metric: Monthly CH₄ flux at held-out sites, bias against observations
  goal: within ±20%
- metric: Wall time for one global year at 0.25°, one 64-core CPU node
  goal: ≤ 10 min
compute: Driver data on a global grid for several decades. CPU-hours per run, and a few weeks of development.
starting_points:
- name: CTSM
  url: https://github.com/ESCOMP/CTSM
  note: The community land model includes a methane module you can compare against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Wetlands are the largest natural source of methane. The gas comes from microbes in waterlogged soil, and the rate depends on temperature, the amount of carbon available to microbes, and how much of the soil is flooded. Flooding changes from season to season and year to year, and satellites now measure it across the globe.

Global wetland models use these drivers, but they disagree widely about how much methane wetlands emit. Part of the disagreement is in how wetland extent is defined. Part is in the process rules, which are usually tuned to a few sites.

This problem asks for a process-based wetland methane model driven by satellite flooding data that matches flux measurements at sites it was not tuned on.

## Why it matters

Methane budgets and climate projections need wetland emissions that respond to a warming climate. A reusable model that runs globally, with clear links to flooding, lets researchers test scenarios and explain their differences.

## The benchmark

Status: **needed**.

Held-out sites are eddy-covariance and chamber flux records from public databases, not used in tuning. The model is driven by the same satellite flooding and reanalysis forcing at each site. Some sites and years are held out by the benchmark keepers and added after the code is frozen.

The harness reports monthly correlation and bias at held-out sites, the global annual emission compared with the range of published top-down estimates, and the wall time for one global year at 0.25° on one 64-core CPU node.

## What exists today

Process models of wetland methane exist in several land models. Their totals are sensitive to the choice of wetland extent and to the soil carbon they receive. Published global totals vary widely, and the differences are not fully explained. Satellite flooding products exist, but groups use them in different ways. Few models are tested against many flux sites at once.

## Where to start

Start from an existing process model and check it against flux sites in a single region. Replace fixed wetland maps with a flooding product, and see how much the result changes. Tune only a few parameters, and keep the rest fixed. Hold out sites from the start. Report the sensitivity to wetland extent as well as the total emission.

## What counts

Meeting all three targets is a full solution. A model that matches the sites well but misses the runtime target earns partial credit for the first two.
