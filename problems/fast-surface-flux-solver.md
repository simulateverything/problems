---
id: fast-surface-flux-solver
title: A robust solver for surface heat and momentum fluxes
short: A numerical routine that works out how much heat, moisture and momentum pass between the ground or sea and the air, in a few steps.
field: climate
tags:
- surface fluxes
- bulk formula
- numerical methods
- monin-obukhov
- vectorised code
difficulty: 14
benchmark: needed
status: open
reviewed: false
unlocks: Models could compute surface exchange at every point in every time step, with no failures on odd cases such as night-time frost.
target:
- metric: Momentum, heat and moisture fluxes, against a high-accuracy iterative solution on a set of profiles (relative error)
  goal: ≤ 0.1 %
- metric: Wall time for 10⁶ calls, one 64-core CPU node
  goal: ≤ 2 s
- metric: 'Pass or fail: no failure to converge on a set of hidden extreme profiles'
  goal: Pass
compute: Weeks of work on a laptop. Reference solutions are cheap to compute.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The surface exchanges momentum, heat and moisture with the air above it. In a model, these exchanges are computed from the wind and temperature near the ground, the surface properties and the stability. Because the stability depends on the fluxes, the calculation must be solved iteratively.

Standard codes use a few fixed iterations or a root-finder. They can fail on odd cases, such as very stable nights, very rough surfaces or near-zero wind. A failure can stop a whole model run, or give fluxes that drift over time.

This problem asks for a surface flux routine that matches a high-accuracy solution on a wide range of conditions, never fails on realistic profiles and runs fast when vectorised over grid points.

## Why it matters

Weather and climate model developers would use it on day one in every model time step. A reliable routine removes a common cause of crashes and slow runs.

## The benchmark

Status: **needed**.

The reference is a high-accuracy iterative solution on a large set of surface conditions, drawn from observations and model output. A hidden set of extreme conditions is generated after the routine is frozen and kept back by the benchmark keepers. The harness reports the relative errors in each flux, counts failures on the hidden set and times 10⁶ calls on one 64-core CPU node.

## What exists today

Standard surface flux routines are used in most weather and climate models. They are accurate for typical conditions, but a few fail in very stable or near-calm cases. Vectorised versions exist, but robust, open routines that cover all extreme cases are less common than the standard codes.

## Where to start

Write a reference solution with many iterations and a tight tolerance. Build a fast solver with bounds on the stability variable, and a safe bracketing step when the first guess fails. Handle near-zero wind and very stable cases explicitly. Test on observed and synthetic profiles, and vectorise over grid points.

## What counts

Meets the target if all three lines pass on the hidden set. Partial credit for a routine that is accurate and never fails but misses the time goal, or one that is fast but fails on a few extreme cases.
