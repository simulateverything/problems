---
id: 3d-halo-current-disruption-simulation
title: Full 3D disruption simulation with halo currents
short: A fusion plasma simulation that follows a disruption in three dimensions, including the currents that flow through the vessel and push on it.
field: plasma
tags:
- disruption
- halo current
- 3d
- extended mhd
- vessel forces
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: Vessel force limits could be checked from a simulation that includes the halo currents, not from scaled data.
target:
- metric: Halo current magnitude and toroidal peaking factor vs measured values on held-out public discharges, relative error
  goal: ≤ 30 %
- metric: Thermal quench duration and current quench rate vs reference nonlinear MHD (JOREK or M3D-C1), held-out case, relative difference
  goal: ≤ 25 %
- metric: Wall time for one full disruption simulation, one 8-GPU node
  goal: ≤ 5 days
compute: Many thousands of GPU-hours for the reference set and development. Each full case needs a long run with a fine grid near the wall.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A disruption can push a large current through the plasma edge and into the vessel. These halo currents flow partly along the walls, and their size and their spread around the torus set the sideways forces on the vessel. Those forces are a major design limit for large tokamaks.

A full simulation of the disruption must include the three-dimensional MHD of the plasma, the currents in the wall, and the edge where the plasma touches the vessel. The plasma changes shape quickly, and the coupling to the wall is strong. Established codes can run these cases, but each takes a long time on a large cluster.

The problem asks for a GPU code that simulates a disruption in three dimensions, including halo currents, and reproduces a reference nonlinear code on a held-out case and measured halo currents on public discharges.

## Why it matters

Vessel designers need halo current forces to size supports and check the vessel. On day one, a team could test a design against a simulated disruption and find the forces at each support.

## The benchmark

Status: **needed**.

The reference is a published nonlinear disruption run from an established code, with its thermal and current quench times and halo current, and measured halo currents from public discharges. A second scenario with a different shape and current is generated after the code is frozen and held out. The harness compares the halo currents and quench times on both, and times one full run on one 8-GPU node.

## What exists today

JOREK and M3D-C1 are established nonlinear MHD codes that simulate disruptions in three dimensions, and they have been compared with measured halo currents for several cases. Their runs are long and need the largest clusters. GPU versions exist in parts. The halo current depends on the wall model and the edge physics, and those choices differ between codes.

## Where to start

Start with a simple disruption case and reproduce the thermal quench. Add the wall currents and check them against the reference. Then include the halo current path and compare the peaking factor. Use a grid that refines near the wall, and check convergence. Profile the implicit solves. Report the wall model used, since it changes the halo current.

## What counts

A code that meets the halo current, quench and timing targets on the held-out case meets the problem. Partial credit goes to a code that matches the thermal quench but not the halo current, or one that reproduces the halo current on one device only.
