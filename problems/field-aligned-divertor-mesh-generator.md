---
id: field-aligned-divertor-mesh-generator
title: Automatic field-aligned mesh generator for divertor geometry
short: A tool that builds the computing grid for a fusion plasma's divertor so that it follows the magnetic field, from a given wall and coil layout.
field: plasma
tags:
- mesh generation
- divertor
- field-aligned grid
- magnetic field
- geometry
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Edge grids for a new divertor design could be made in hours, not weeks, so more shapes get tested.
target:
- metric: Fraction of grid cells with skew or aspect ratio above the code's limit, benchmark divertor geometries
  goal: ≤ 1 %
- metric: Field-line alignment error of the grid, mean angle, benchmark geometries
  goal: ≤ 1°
- metric: Time to generate a mesh for one divertor geometry, one 16-core CPU node
  goal: ≤ 1 h
compute: A 16-core CPU node for development. The meshing itself is cheap, but checks against an existing edge code need a few runs.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An edge code solves its equations on a grid. For a tokamak divertor, the best grid follows the magnetic field lines, so that heat and particles flow along the grid rows. A grid that cuts across the field gives smeared heat fluxes and numerical errors near the plate.

Building such a grid by hand for a complicated divertor takes weeks of work, and small changes to the wall or coil layout mean starting again. The grid must also avoid tiny or badly shaped cells near the corners where the plate meets the wall.

The problem asks for an automatic tool that builds a field-aligned divertor grid from a wall and magnetic layout, with cell quality and field alignment checked against benchmark geometries.

## Why it matters

Edge modelers build a new grid for each divertor design. On day one, a designer could give the tool a new layout and get a usable grid for an edge run in the same day.

## The benchmark

Status: **needed**.

The test set is a few published divertor geometries with known good grids, used during development, plus a set of new layouts generated after the tool is frozen and held out. The harness measures the fraction of poor cells, the alignment error against the field lines, and the meshing time on one 16-core node.

## What exists today

Field-aligned grid generators exist in several edge and fusion mesh tools, and many groups build grids by hand for specific designs. Automatic generation for complicated, shaped divertors that meets the cell-quality limits of edge codes across many layouts is not standard, and tools are often tied to one code.

## Where to start

Start with a simple divertor geometry and generate a field-aligned grid from traced field lines. Check the cell quality, then add the corner and plate regions. Try a few smoothing steps to remove poor cells. Test the tool on the held-out layouts, and record every layout where the grid fails the quality check. Keep the output format simple, so that it can be read by more than one edge code.

## What counts

A tool that meets the cell-quality, alignment and timing targets on the held-out layouts meets the problem. Partial credit goes to a tool that makes good grids for simple divertors only, or one that meets the quality targets but takes much longer than the target.
