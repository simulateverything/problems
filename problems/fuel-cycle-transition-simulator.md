---
id: fuel-cycle-transition-simulator
title: A fuel cycle transition simulator for reactor fleets
short: A simulator that tracks how a fleet of reactors moves from one fuel cycle to another, including the stocks of fuel and waste along the way.
field: nuclear
tags:
- fuel-cycle
- simulation
- reactor-fleet
- material-flow
- nuclear-energy
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Planners could test transitions between fuel cycles across a whole fleet, and see the material needs and waste stocks for each scenario.
target:
- metric: Fissile material inventory vs a reference fleet model for 8 fresh transition scenarios, mean relative error
  goal: ≤ 2 %
- metric: Mass conservation over a 100-year scenario, relative error in total heavy metal
  goal: ≤ 10⁻⁶
- metric: Wall time for one 100-year scenario with 50 reactors, one 8-core laptop CPU
  goal: ≤ 10 min
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: A material balance for each reactor and facility at each time step over a century. Minutes on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Nuclear fleets change fuel types over decades, for example when fast reactors or recycled fuel are introduced. The change needs new fuel fabrication, reprocessing and waste storage, and each step depends on the stock of material that is already available. Planners compare scenarios by tracking these stocks year by year. Existing fleet models are often closed or hard to check, and they handle the link between reactor physics and facilities in simple ways. The ask is an open simulator that tracks material flows and stocks across a fleet, conserves mass, and reproduces a reference fleet model for fresh transition scenarios.

## Why it matters

Energy planners and waste managers need the material needs of each transition. On day one, a planner runs three scenarios and compares fissile stocks and waste by decade.

## The benchmark

Status: **needed**.

Reference values come from a published fleet model for a set of transition scenarios. Eight fresh transition scenarios form a blind, held-out set kept by benchmark keepers, and the author does not see the reference output. The harness compares fissile inventories on that set, checks mass conservation, and times one scenario on an 8-core laptop CPU.

## What exists today

Fleet transition models have been published for several fuel-cycle studies. Their reactor physics is usually simplified, and their facility rules are often specific to one country. Open, documented simulators with mass conservation checks are few.

## Where to start

Model a single reactor type with one fuel cycle and a fixed fabrication capacity. Track fresh fuel, spent fuel and waste over 50 years, and check mass conservation. Add a second reactor type and a reprocessing facility. Then compare with the reference scenarios and extend to the blind set.

## What counts

Meeting the target means passing all four lines on the blind scenarios. Partial credit goes to a simulator that conserves mass and matches the reference fissile inventory within 5 % for one fleet scenario.
