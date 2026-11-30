---
id: dust-flake-transport-wall-erosion
title: Simulation of dust and flakes from eroded fusion walls
short: A simulation of how dust particles and flakes form on fusion walls and move through the plasma, where they can deliver impurities or fuel.
field: plasma
tags:
- dust
- flakes
- wall erosion
- particle transport
- fusion safety
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Operators could predict where dust will build up and how much fuel it can carry, before the material is found in the machine.
target:
- metric: Dust size distribution and deposition location vs measured dust collected from published campaigns
  goal: Within a factor of 2
- metric: Fraction of dust that enters the core plasma, vs a reference particle code on benchmark geometries
  goal: Within 20%
- metric: Wall time for 10⁵ dust particles, one 32-core CPU node
  goal: ≤ 6 hours
compute: Tracking many dust particles through a plasma edge field needs a large number of trajectories and time steps. A campaign-scale study runs on a CPU cluster for a day.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Erosion and flaking from fusion walls release small particles, called dust. Some of these particles are charged or are carried by plasma flows, and some can enter the core. Dust can carry tritium and metallic impurities, and it can build up in places where it is hard to remove.

The dust has to be produced first, then charged, then carried across the edge plasma and deposited. Each step depends on the particle size, the plasma conditions and the wall. Current models use simplified rules for these steps.

This problem asks for a simulation that follows dust particles from their origin on the wall to their deposition, including their charging and transport in the edge plasma. It must match measured dust from published campaigns and a reference particle code on the fraction that reaches the core.

## Why it matters

Fusion operators and safety teams need to know where dust collects and how much fuel it holds. On day one, a team would run the simulation on the planned machine geometry and find the places where dust is most likely to build up.

## The benchmark

Status: **needed**.

Reference data are dust size distributions and deposition locations from measured dust collected in published campaigns, and core-entry fractions from a reference particle code on public benchmark geometries. A held-out set of geometries and plasma states is generated with a fixed seed after the simulation is frozen, and each is checked against the reference code.

The harness reports size and location error, core-entry error and wall time on one 32-core CPU node.

## What exists today

Dust production and transport codes exist in several laboratories, but most are not open. Measured dust is often collected without a full record of the plasma conditions, which limits the comparison. Honest status: the individual steps are studied, but a validated, open, end-to-end simulation of dust from wall to deposition is not in place.

## Where to start

Start with a dust-charging model for a single particle size in a uniform plasma, and check it against analytic charge limits. Add the edge flow from a public input and track particles to the wall. Validate the deposition pattern on one published campaign, and then the core-entry fraction against a reference code. Report which steps dominate the error.

## What counts

A simulation that meets the size and location targets against published dust, and the core-entry target against a reference code, within six hours on one 32-core node, meets the goal. Partial credit goes to a simulation that covers dust transport on benchmark geometries without the measured comparison.
