---
id: time-dependent-free-boundary-equilibrium-evolution
title: Time-dependent free-boundary equilibrium evolution with eddy currents
short: A tool that follows how a tokamak plasma's shape changes during a discharge, as the coil and wall currents shift around it.
field: plasma
tags:
- equilibrium evolution
- eddy currents
- tokamak
- free boundary
- time-dependent
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Ramp-up and ramp-down plans could be checked for coil and wall limits before each shot.
target:
- metric: Plasma boundary and current evolution vs a reference time-dependent code, benchmark discharge, mean difference
  goal: ≤ 2 % of the minor radius
- metric: Eddy current in the vessel wall vs reference, benchmark discharge, relative error
  goal: ≤ 10 %
- metric: Wall time for a full discharge simulation, one 64-core CPU node
  goal: ≤ 10 min
compute: A CPU node for each discharge. Reference runs come from an established time-dependent equilibrium code.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

During a tokamak discharge, the plasma current and pressure change, and the coil currents must change with them. The plasma edge moves, and eddy currents flow in the metal of the vessel wall. Those eddy currents push back on the plasma, so the plan for the coils depends on the wall as well as the plasma.

The time-dependent problem couples the equilibrium at each moment with the circuit equations for the coils and the wall. Each time step needs an equilibrium solve, and the steps must be small enough for the wall currents to settle. The cost of a full discharge can be long for a design study with many plans.

The problem asks for a time-dependent free-boundary solver with eddy currents that tracks a benchmark discharge and matches a reference code on the plasma boundary and wall currents.

## Why it matters

Operations and design teams need to check the coil and wall limits for each planned discharge. On day one, a team could simulate a new ramp plan and find the step that breaks a limit before the shot.

## The benchmark

Status: **needed**.

The reference is a published benchmark discharge run in an established time-dependent equilibrium code, with its boundary history and wall currents. A second discharge with different ramps is generated after the solver is frozen and held out. The harness compares boundary and wall current histories on both, and times one full simulation on one 64-core CPU node.

## What exists today

Time-dependent equilibrium codes with eddy currents are used in planning and control studies. They match measured discharges reasonably well, but their accuracy depends on the wall model and on the time step. Fast versions for bulk planning are less common, and their checks against measured data are limited.

## Where to start

Start with a single time-dependent benchmark and reproduce the boundary history with a fixed wall model. Then add eddy currents and compare the wall currents. Choose the time step by checking convergence, not by fixed rule. Test the held-out discharge once the code is frozen. Report the time steps and wall models used, and where the wall currents differ from the reference.

## What counts

A solver that meets the boundary, eddy current and timing targets on the held-out discharge meets the problem. Partial credit goes to a solver that matches the boundary history with no wall currents, or one that reproduces the wall currents on the base discharge only.
