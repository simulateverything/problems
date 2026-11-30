---
id: triangular-j1j2j3-phase-boundary-tool
title: A phase boundary mapper for triangular-lattice magnets
short: A tool that maps where the ground state of a frustrated triangular-lattice spin model changes its character, using many small calculations.
field: quantum-matter
tags:
- phase-diagram
- triangular-lattice
- frustrated-magnets
- exchange-couplings
- automation
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Materials researchers could place a measured magnet on the phase diagram of its exchange couplings, instead of relying on one hand-picked model point.
target:
- metric: Position of the phase boundary between two ground-state phases in the J2/J1 plane, against a converged reference, absolute error in J2/J1
  goal: ≤ 0.02
- metric: Fraction of 30 held-out coupling points where the phase label is correct, against a converged reference
  goal: ≥ 90%
- metric: Wall time for a full phase map with 200 coupling points, one 32-core CPU node
  goal: ≤ 48 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few CPU-days for a full map on one node. The points are independent and can run in parallel.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A triangular-lattice magnet with competing neighbour couplings can order in several ways, or form a spin liquid. Which phase appears depends on the ratio of the couplings, and the boundaries between phases are not always sharp in finite calculations. Many papers map only a few points in the plane.

To place a real material on the phase diagram, one needs the boundaries accurately and a label for each point. Finite-size effects shift the boundaries, and a label from one cluster can be wrong. Mapping the whole plane by hand is slow and inconsistent.

The task is to build a tool that scans a grid of couplings for a triangular J1-J2 model with a third neighbour term, labels each point with its ground-state phase, and locates the boundaries with a stated error.

## Why it matters

Materials researchers fitting exchange couplings to a triangular magnet would use it on day one to see which phase their material is closest to, and how sensitive that answer is to the fit.

## The benchmark

Status: **needed**.

A converged reference phase map comes from an independent code on a set of lattice sizes, extrapolated to the infinite-size limit. The benchmark keepers choose 30 held-out coupling points and two boundary segments after the tool is frozen. Reference hardware is one 32-core CPU node. The harness reports the boundary error, the label accuracy and the run time.

## What exists today

Phase diagrams for the triangular J1-J2 model have been mapped by several groups with exact diagonalization, DMRG and other methods. Mapping with the third-neighbour term is less complete, and boundaries shift with cluster size. A general open tool that does the scan and the boundary search with a documented error is not standard.

## Where to start

Scan a coarse grid of J2/J1 values on a small cluster and label each point by its ground-state momentum and degeneracy. Refine the grid near the boundaries and locate them by bisection. Repeat on two cluster sizes and extrapolate. Add the third-neighbour term, and compare with the reference on the held-out points.

## What counts

Meets the target if the boundary, label and time lines hold on held-out points. Partial credit goes to a coarse map that labels the known phases correctly and to a boundary located within 0.05 at one segment.
