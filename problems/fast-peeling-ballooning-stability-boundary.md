---
id: fast-peeling-ballooning-stability-boundary
title: Fast peeling-ballooning stability boundary for pedestals
short: A quick tool that finds the edge pressure and current limit above which a fusion plasma's edge becomes unstable, for any shape.
field: plasma
tags:
- peeling-ballooning
- pedestal
- mhd
- stability
- edge
difficulty: 27
benchmark: needed
status: open
reviewed: false
unlocks: Pedestal design limits could be mapped across a whole family of shapes in a short run, before choosing a point for detailed work.
target:
- metric: Stability boundary (pressure gradient and current density limit) vs a reference peeling-ballooning code, benchmark shapes, relative difference
  goal: ≤ 3 %
- metric: Stable or unstable classification vs reference, held-out shapes, fraction correct
  goal: ≥ 98 %
- metric: Time to map the boundary for one shape, one 64-core CPU node
  goal: ≤ 10 s
compute: A CPU node for the stability calculations. Reference boundaries come from a peeling-ballooning code and are cheap to generate.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The pedestal is the steep edge of a high-confinement tokamak plasma. It can become unstable in two ways. The peeling mode is driven by the edge current, and the ballooning mode by the pressure gradient. Together they set a stability boundary in the space of pressure gradient and current. Operators want the pedestal to sit just inside that boundary.

Finding the boundary means solving an ideal MHD eigenvalue problem for many edge profiles, and it must be repeated for each shape. Reference codes do this well but each boundary takes time, so designers rarely map many shapes.

The problem asks for a fast tool that finds the boundary for a given shape and matches a reference code on held-out shapes.

## Why it matters

Pedestal designers and operators use the stability boundary to choose a safe edge target. On day one, a team could place the target pedestal for a candidate shape with a clear margin to the boundary.

## The benchmark

Status: **needed**.

The reference is the stability boundary from an established peeling-ballooning code for a set of benchmark shapes. The held-out shapes are generated after the tool is frozen. The harness compares the boundaries and the stable or unstable labels on that set, and times one boundary map on one 64-core node.

## What exists today

Established peeling-ballooning codes are used in pedestal studies and are well checked against experiment for many shapes. The boundary takes minutes per shape in many setups, and fast approximations are less accurate near the boundary, where the choice matters most. Mapping the boundary across a range of shapes is still done shape by shape.

## Where to start

Start with a circular shape and reproduce the boundary from the reference code. Then move to shaped benchmarks. Use a fast eigenvalue solve with a good initial guess from the previous point on the boundary. Check the labels near the boundary, since small errors matter most there. Report shapes where the fast tool and the reference disagree on the label.

## What counts

A tool that meets the boundary, classification and timing targets on the held-out shapes meets the problem. Partial credit goes to a tool that matches the reference on circular shapes only, or one that matches the boundary but mislabels points near it.
