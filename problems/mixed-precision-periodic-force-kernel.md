---
id: mixed-precision-periodic-force-kernel
title: A mixed-precision force kernel for periodic boxes
short: A way to do most of the gravity arithmetic in cheaper number formats, while keeping the final forces as accurate as full-precision runs.
field: cosmology
tags:
- gravity
- mixed-precision
- gpu
- n-body
- periodic-boundary
difficulty: 27
benchmark: needed
status: open
reviewed: false
unlocks: Large gravity runs could use much less GPU time, so more boxes and more random seeds fit in a fixed budget.
target:
- metric: Maximum relative force error vs double-precision direct sum (periodic Ewald reference) on 10,000 configurations generated after freeze
  goal: ≤ 10⁻³
- metric: Force evaluations per second for 10⁷ interactions, one H100 GPU, vs the double-precision kernel on the same card
  goal: ≥ 2×
- metric: Energy drift over 1,000 steps in a 256³-particle periodic box, vs double-precision run
  goal: ≤ 10⁻⁴ of total energy
compute: A single GPU for development and testing. The reference sums need a CPU node or a double-precision GPU run.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a periodic box, every particle feels the pull of all its images in neighbouring copies of the box. The usual way to sum this uses a split into a short-range part and a smooth long-range part. Both parts are dense arithmetic, which GPUs do well, but they are often run in double precision to protect the answer.

Double precision is slow on most GPUs. Single or half precision is fast, but rounding errors can build up and bias the forces, especially for particles that nearly cancel. The question is how to split the arithmetic so that only the parts that need precision get it, and the rest runs fast.

The ask: a periodic force kernel that mixes number formats, with a measured error bound against a double-precision reference, and a clear speed gain on one modern GPU.

## Why it matters

Groups that run many simulations with the same code use this to fit more runs in one allocation. On day one, a lab would rerun its standard box with a new set of seeds and compare the results.

## The benchmark

Status: **needed**.

The reference is a double-precision Ewald sum computed on a CPU node, using the same particle positions. Test configurations use random seeds generated after the kernel is frozen. The harness checks relative force error, reports throughput on one H100 GPU against the double-precision kernel on the same card, and measures energy drift over a fixed run length.

## What exists today

Most production gravity codes use mixed or single precision for the bulk of their force sums and keep double precision for accumulation. This works well for typical boxes. Error behaviour near particle pairs that nearly cancel is less often tested directly. Public reports of how errors grow with box size and particle count are sparse, so users often rely on rules of thumb rather than a measured bound.

## Where to start

Start from a double-precision reference and find which terms in the periodic force sum carry most of the rounding error. Move the rest to single precision, and check that errors do not grow with particle count. Try compensated summation for the accumulator and see how much it costs. Test on configurations with many near-cancelling pairs, because those are the hard cases. Report the speed gain on a named GPU for every configuration, not just the best one.

## What counts

A solution meets the target when the force error line and the speed line are both met on the reference configurations. Partial credit goes to a kernel that meets the force error line with a smaller speed gain, or one that gives a bound on error as a function of box size.
