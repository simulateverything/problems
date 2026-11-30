---
id: eddy-current-vessel-force-gpu-solver
title: GPU eddy current solver for vessel forces in disruptions
short: A graphics-chip solver for the currents induced in a fusion vessel's metal walls during a disruption, and the forces they produce.
field: plasma
tags:
- eddy currents
- vessel forces
- gpu
- disruption
- electromagnetic
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Wall currents and forces could be computed for each design variant in an afternoon, so the vessel can be designed against them.
target:
- metric: Induced wall current distribution vs measured wall currents in public disruption data, held-out devices, relative error
  goal: ≤ 20 %
- metric: Net vessel force vs a reference eddy current code on held-out geometries, relative difference
  goal: ≤ 5 %
- metric: Wall time for one 3D eddy current solve over a full vessel, one H100 GPU
  goal: ≤ 10 min
compute: One GPU for development and timing. Reference solutions come from an established eddy current code on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When plasma current changes quickly, the metal vessel around it carries eddy currents that try to keep the magnetic flux constant. These currents are strong during a disruption, and they push on the vessel and feed back onto the plasma. The vessel's shape, its gaps and its joints decide how they flow.

The calculation is a three-dimensional electromagnetic problem on a complicated geometry, with thin walls and many gaps. Solvers handle it on CPUs, and a full vessel solve takes a long time. A design study that changes the vessel must solve it again for each change.

The problem asks for a GPU eddy current solver for the full vessel, which matches a reference code on held-out geometries and reproduces the wall currents measured on public devices.

## Why it matters

Vessel and coil designers need the wall currents and forces to size supports and to plan control. On day one, a team could test a vessel change against the forces it would see, in one day.

## The benchmark

Status: **needed**.

The reference is a set of eddy current solutions from an established code for several vessel geometries, plus measured wall currents from public disruption data. The held-out geometries are generated after the solver is frozen. The harness compares the net force on each geometry with the reference, compares wall currents with measurements, and times one full solve on one H100.

## What exists today

Established eddy current codes handle full vessels and are used for design and for analysis of discharges. They are accurate but slow for many variants. GPU versions of the thin-wall and volume solvers exist in parts. Checks of the forces against the measured wall currents are limited to a few devices.

## Where to start

Start with a simple axisymmetric vessel and reproduce the reference wall currents. Then add the three-dimensional gaps and joints, and check the net force. Use a solver that handles thin walls efficiently. Profile the matrix assembly and the solve separately. Report which geometric features change the force the most, and how well the solver resolves them.

## What counts

A solver that meets the wall current, force and timing targets on the held-out geometries meets the problem. Partial credit goes to a correct axisymmetric solver, or one that matches the net force on one vessel but not on the others.
