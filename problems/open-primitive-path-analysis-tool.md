---
id: open-primitive-path-analysis-tool
title: Fast open tool for entanglement analysis of polymer melt snapshots
short: A program that reads a simulated polymer melt and finds the tangled network of its chains, so entanglement can be counted.
field: soft-matter
tags:
- primitive path analysis
- entanglement
- polymer melt
- topology
- analysis
difficulty: 24
benchmark: needed
status: open
reviewed: false
unlocks: Entanglement length could be measured routinely from every melt simulation, so chain structure and flow can be linked directly.
target:
- metric: Entanglement length (monomers per entanglement) for polyethylene-like and bead-spring melts, against the published primitive path analysis results
  goal: ≤ 5 % deviation
- metric: Wall time for a melt of 10⁶ beads, one 64-core CPU node
  goal: ≤ 10 min
- metric: Agreement with the reference analysis on the same snapshots, fraction of chains with identical entanglement count
  goal: ≥ 95 %
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few CPU hours for validation on stored snapshots. The tool needs no GPU.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Writes the melt snapshots that the analysis reads.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Long polymer chains in a melt pass through each other, but they cannot cut through each other. This makes a tangled network. Primitive path analysis finds the shortest path each chain can take through this network, while keeping its ends fixed. The number of kinks in that path sets the entanglement length, which controls how the melt flows.

The analysis is slow and depends on the algorithm details. Small choices about how to shorten the path change the count, and the existing tools are not always easy to run on large melts. Results from two codes can differ, which makes comparison between groups hard.

The task is an open, fast tool that reads a snapshot and reports the entanglement length. It should match the published method on test melts and run on million-bead systems in minutes on one CPU node.

## Why it matters

Polymer physicists use entanglement length to link a melt's structure to its flow. On day one, a fast tool lets them measure entanglement for every simulated melt, and compare results across groups.

## The benchmark

Status: **needed**.

The reference is the published primitive path analysis applied to shared snapshots of bead-spring and polyethylene-like melts, generated with a public code such as LAMMPS. The held-out part is a set of snapshots with chain lengths and densities that are not used during development. The harness compares entanglement lengths and per-chain counts with the reference analysis, and measures run time on one 64-core node.

## What exists today

Primitive path analysis is an established method, and several research codes implement it. These codes are used by specialists and are not always packaged for general use. Speed at million-bead scale is not standard across them, and results are not always compared on shared test sets.

## Where to start

Implement the algorithm on a small melt where the reference result is known. Use a fixed shortening rule and check that the count is stable under small changes in step size. Add a cell-based neighbour search so that large melts fit in the time budget. Then compare per-chain counts on a shared set of snapshots and fix any systematic mismatch.

## What counts

A tool meets the target if it passes the entanglement, speed and agreement lines together. Partial credit goes to a tool that matches the reference on bead-spring melts, even if the polyethylene-like check is missed.
