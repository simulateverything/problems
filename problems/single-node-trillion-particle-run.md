---
id: single-node-trillion-particle-run
title: A trillion-particle dark matter run on one GPU node
short: A gravity code that can hold and move a trillion dark matter particles on a single machine with eight graphics cards, with a clear memory budget.
field: cosmology
tags:
- n-body
- large-scale
- gpu
- memory
- gravity
difficulty: 74
benchmark: needed
status: open
reviewed: false
unlocks: Cosmologists could run the largest boxes on a single machine, which would let small groups compete with national facilities.
target:
- metric: Number of dark matter particles held and evolved in one run, one node with 8 H100 GPUs and 2 TB of host memory
  goal: ≥ 10¹² particles
- metric: Halo mass function error vs a validated reference code at the same box size, mass range above 10¹³ solar masses
  goal: ≤ 2%
- metric: Wall time to z = 0 for the 10¹² particle run, one node with 8 H100 GPUs
  goal: ≤ 14 days
compute: A single node for the full run, with storage for many terabytes of output. Development needs smaller runs on the same code.
starting_points:
- name: AbacusSummit
  url: https://abacussummit.readthedocs.io
  note: Public documentation for very large gravity-only simulations, a useful picture of what large boxes require.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The largest gravity runs now use trillions of particle-like tracers across many nodes. Each particle carries positions, velocities and identifiers, so memory and storage grow with particle count. A run of this size on one node is limited by the GPU memory, the host memory, and the cost of writing output.

Fitting the run means compressing state, streaming output, and keeping the force solver within a fixed memory budget. Each of these choices can change the accuracy of the halos that come out of the run.

The ask: a gravity code that holds 10¹² particles on one eight-GPU node, keeps halo statistics accurate, and finishes a full run to z = 0 in a set time.

## Why it matters

Large survey teams need the largest boxes to cover the volume of their data. On day one, a small group would use this code to run a single very large box and publish its halo catalog for others to use.

## The benchmark

Status: **needed**.

The reference is a validated large-scale run with the same initial conditions, at a smaller box size where the reference code can run. Initial conditions use seeds chosen after the code is frozen. The harness reports the number of particles held on one node, the halo mass function error above 10¹³ solar masses, and the wall time to z = 0.

## What exists today

The largest public gravity runs use many nodes, typically in large national facilities. Single-node runs of comparable size have not been reported widely. Codes that run at scale use domain decomposition and parallel output, which would need careful adaptation to one node. Memory use for each particle is often close to the limit of what a single node can hold.

## Where to start

Begin by measuring the memory footprint of a single-node run at smaller particle counts, and find the largest particle count that fits. Stream the output to disk and compress the particle state where it is safe. Check that halo statistics do not change with compression or with the output schedule. Run a medium box to measure the time per step, then extrapolate to the full run and check the estimate with a partial run.

## What counts

A solution meets the target when it holds at least 10¹² particles on one node, meets the halo mass function line, and finishes to z = 0 within the time line. Partial credit goes to a run that holds 10¹² particles but misses the time line, or one that meets the halo line at a smaller particle count.
