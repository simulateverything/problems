---
id: fast-field-line-divertor-heat-footprint
title: Fast field-line tracing of divertor heat footprints
short: A quick tool that follows magnetic field lines to predict the pattern of heat landing on a fusion reactor's divertor plate.
field: plasma
tags:
- divertor
- field lines
- heat load
- magnetic field
- tracing
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Heat footprints could be checked for every coil and shape change in a design study, in the time it takes to make coffee.
target:
- metric: Heat footprint width and peak position vs full edge code on the benchmark geometry, relative difference
  goal: ≤ 10 %
- metric: Field-line connection length map vs reference field-line tracer, mean relative difference
  goal: ≤ 1 %
- metric: Wall time for a full footprint map of one geometry, one laptop CPU
  goal: ≤ 60 s
compute: A laptop CPU is enough for development. Reference maps come from existing field-line tracers and from a few edge code runs.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a tokamak or stellarator, magnetic field lines that leave the hot core end on the divertor plate. Where they land decides where the heat falls. A small change in the coil currents or the plasma shape can move the landing spot, and a steep footprint can overheat a narrow part of the plate.

Tracing field lines is simple in principle, but the divertor geometry is complicated, and the answer depends on the details of the plate shape and the edge heat flux. Full edge codes give the most accurate footprints, but they are too slow to run for every design change.

The problem asks for a fast field-line tool that predicts the heat footprint and matches a full edge code on a benchmark geometry.

## Why it matters

Divertor designers check footprints after every change to coils or plate shape. On day one, a team could scan coil settings and reject the ones that put heat onto a narrow area.

## The benchmark

Status: **needed**.

The reference is a footprint map from a full edge code and a field-line connection length map from an established field-line tracer, both for a published benchmark geometry. A second geometry is generated after the tool is frozen and held out. The harness compares the footprints and connection lengths on both, and times a full map on one laptop CPU.

## What exists today

Field-line tracers are standard in fusion codes and are accurate for connection lengths. Footprint predictions usually come from full edge codes, or from simplified mappings that assume a given heat flux profile. Fast tools that combine field-line tracing with a validated heat flux model across geometries are less common.

## Where to start

Start by reproducing the connection length map of the benchmark geometry with a standard tracer, then build the footprint from it. Test the simplest heat flux model first, a decaying profile from the separatrix, and compare with the full edge code. Check how sensitive the footprint is to the plate mesh and the tracing step. Report the geometries where the simple model misses the peak.

## What counts

A tool that meets the footprint, connection length and timing targets on the held-out geometry meets the problem. Partial credit goes to a correct connection length map alone, or to a footprint that matches the full code on the base geometry only.
