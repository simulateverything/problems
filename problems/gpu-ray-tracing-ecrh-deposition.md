---
id: gpu-ray-tracing-ecrh-deposition
title: GPU ray tracer for electron cyclotron heating deposition
short: A graphics-chip tool that traces microwave beams through a fusion plasma to show where the heat is deposited, checked against full-wave results.
field: plasma
tags:
- ecrh
- ray tracing
- gpu
- heating
- microwave
difficulty: 26
benchmark: needed
status: open
reviewed: false
unlocks: Heating beam placement could be optimized in a design study, with many steering angles tested in minutes.
target:
- metric: Power deposition profile vs a full-wave code on the benchmark cases, relative difference in the peak location and width
  goal: ≤ 5 %
- metric: Absorbed power fraction vs the full-wave reference, benchmark cases, absolute difference
  goal: ≤ 0.02
- metric: Wall time for one deposition map over 500 beam angles, one H100 GPU
  goal: ≤ 60 s
compute: One GPU for development and timing. Reference maps come from a full-wave code run on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Electron cyclotron heating sends microwaves into a fusion plasma, where they are absorbed at a set magnetic resonance. The absorption spot depends on the beam angle, the magnetic field and the density. Operators steer the beam to place the heat where it is most useful, for example to hold back an instability.

A ray tracer follows the beam as a set of rays through the plasma. It is fast, and it is accurate when the waves are short compared with the plasma. Near the resonance, and in plasmas where the beam spreads, the ray picture can fail, and a full-wave code is needed to check it.

The problem asks for a GPU ray tracer that gives the deposition profile across many beam angles, and matches a full-wave code on benchmark cases where the ray picture holds, and flags the cases where it does not.

## Why it matters

Heating and control teams place the microwave beams before every discharge. On day one, a team could scan steering angles and pick the one that deposits heat at the target radius.

## The benchmark

Status: **needed**.

The reference is a set of full-wave deposition profiles from an established code on benchmark plasmas and beam angles. A second set of plasmas and angles is generated after the tracer is frozen and held out. The harness compares the profile peak location, width and absorbed power on that set, and times a full angle scan on one H100.

## What exists today

Ray tracing codes for electron cyclotron heating are standard and used in operations, and they agree well with full-wave codes when the waves are short. Full-wave codes are more accurate for the edge and for strong absorption, and are slower. GPU ray tracers exist in parts, and the flags for when the ray picture fails are not standard.

## Where to start

Start with a simple slab plasma and reproduce the absorbed power from the full-wave reference. Then add the magnetic field geometry and the density profile, and check the peak location. Use a fine ray launch grid and check convergence. Test an angle scan on the benchmark set. Record every case where the ray result differs from the full-wave one by more than the target.

## What counts

A tracer that meets the profile, absorbed power and timing targets on the held-out plasmas meets the problem. Partial credit goes to a tracer that matches the reference on the base plasma, or one that is fast and correct but does not flag its failure cases.
