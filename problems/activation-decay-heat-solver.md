---
id: activation-decay-heat-solver
title: A fast activation and decay heat solver for structural materials
short: A tool that computes how much a material becomes radioactive under neutron exposure, and how much heat its decay gives off afterwards.
field: nuclear
tags:
- activation
- decay-heat
- neutron-activation
- fusion
- materials
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Fusion and fission plant designers could check activation and decay heat for each material choice in minutes, rather than running a slow chain calculation each time.
target:
- metric: Activity of each nuclide vs a reference activation code on 30 fresh irradiation histories, mean relative error for nuclides above 1 % of total activity
  goal: ≤ 5 %
- metric: Decay heat after shutdown vs the reference at 10 cooling times, mean relative error
  goal: ≤ 5 %
- metric: Wall time for one irradiation history with a 3000-nuclide chain, one 8-core laptop CPU
  goal: ≤ 1 min
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: Solving a chain of several thousand nuclides for each irradiation history, a few minutes on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When structural materials are exposed to neutrons, some of their atoms become radioactive. The resulting activity and the heat from its decay matter for maintenance, waste classification and safety after shutdown. The calculation has two parts: neutron-induced reactions create new nuclides, and then those nuclides decay over time. Each part depends on large tables of reaction and decay data. Current codes do this well but are slow to rerun for many materials. The ask is an open solver that gives the activity and decay heat for each material and irradiation history, checked against a reference activation code on fresh histories.

## Why it matters

Plant designers and waste managers need activity and decay heat for each material. On day one, a designer changes a wall material, reruns the calculation, and reads off the decay heat for the first year after shutdown.

## The benchmark

Status: **needed**.

Reference values come from an established activation code run on thirty fresh irradiation histories, with reference data from public evaluations. Benchmark keepers hold back these histories as a blind set, and the author does not see their reference activities. The harness compares nuclide activities and decay heat at fixed cooling times, and times one history on an 8-core laptop CPU.

## What exists today

Established activation codes are used in fusion and fission design, and they are accurate for the materials they were tested on. Reruns for many materials and histories are slow, and the codes differ in their treatment of some reaction channels. Open, fast solvers with a documented test are not common.

## Where to start

Take a small chain of about 100 nuclides for one material, and an irradiation with a single flux. Compute activities and decay heat, and compare with the reference at a few cooling times. Then extend to the full chain, and to several irradiation histories. Check the blind set last.

## What counts

Meeting the target means passing all four lines on the blind histories. Partial credit goes to a solver that matches the decay heat within 5 % for a 100-nuclide chain and a single irradiation.
