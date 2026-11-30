---
id: implicit-vertical-mixing-solver
title: A stable solver for vertical mixing in ocean models
short: A numerical routine that moves heat, salt and momentum between ocean layers in one step, without the instability that breaks simpler solvers.
field: climate
tags:
- vertical mixing
- implicit solver
- tridiagonal
- numerical methods
- ocean models
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Ocean models could take longer time steps near the surface, which cuts the cost of long climate runs.
target:
- metric: Tracer and velocity profiles after one day of strong mixing, against a fine-step reference solution (relative error)
  goal: ≤ 0.1 %
- metric: Wall time for 10⁶ columns with 75 levels, one 64-core CPU node
  goal: ≤ 5 s
- metric: 'Pass or fail: stable and conservative for time steps up to 1 hour in the hidden test set'
  goal: Pass
compute: Weeks of work on a laptop. The reference solutions are cheap to compute.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Ocean models mix each column of water vertically at every time step. Where the mixing is strong, the mixing rate can be much faster than the time step. A simple explicit method then becomes unstable or lets tracers go negative. This forces models to use very short time steps, which makes long runs slow.

The standard fix is an implicit solver, which solves for the new profile in one step. Most codes use a tridiagonal solver that works well. Their handling of the surface layer, of boundary conditions and of sharp changes in the mixing rate is less consistent.

This problem asks for a vertical mixing solver that is stable and conservative for large time steps, that handles boundary conditions and sharp gradients well, and that runs fast over a whole model grid.

## Why it matters

Ocean model developers would use it on day one in any column physics code. A stable solver that accepts longer time steps would lower the cost of every long climate run.

## The benchmark

Status: **needed**.

The reference is a fine-time-step solution of the same mixing problem on a set of test profiles with strong and weak mixing. A hidden set of profiles, generated after the solver is frozen, is kept back by the benchmark keepers. The harness reports the profile error, the stability and conservation checks on the hidden set, and the time for 10⁶ columns on one 64-core CPU node.

## What exists today

Implicit tridiagonal solvers are standard in ocean and atmosphere models. They are stable for most cases, but boundary conditions and sharp changes in the mixing rate can cause errors or lost tracer. Models often limit the time step to avoid these problems, rather than fix the solver.

## Where to start

Write the mixing equation as a tridiagonal system with a flux-form discretisation, and check the conservation of tracers to machine precision. Test with a sharp change in the mixing rate and with strong surface fluxes. Compare with a fine-step reference. Vectorise the solve over columns.

## What counts

Meets the target if all three lines pass on the hidden profiles. Partial credit for a solver that is accurate and conservative on the standard profiles but misses the time goal, or one that is stable but fails on sharp mixing changes.
