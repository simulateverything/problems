---
id: gpu-six-dimensional-vlasov-solver-magnetized
title: Six-dimensional Vlasov solver for magnetized fusion plasma
short: A full six-dimensional grid solver for the particle speeds and positions in a fusion plasma, with no shortcuts, for the most detailed kinetic studies.
field: plasma
tags:
- vlasov
- six dimensional
- kinetic
- gpu
- magnetized plasma
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Fully kinetic calculations of a fusion plasma without reduced geometry, for checking every reduced model against the full physics.
target:
- metric: Linear wave frequency and damping rate in a three-dimensional magnetized benchmark vs the analytic or full-kinetic dispersion relation, relative error
  goal: ≤ 1 %
- metric: Conservation of total energy and particle number over the benchmark run, relative error
  goal: ≤ 10⁻⁴
- metric: Wall time for one 6D benchmark run to a fixed final time, 8 GPUs on one node
  goal: ≤ 3 days
compute: Tens of thousands of GPU-hours for the full run and validation. Memory is the binding limit, since the grid spans six dimensions.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A plasma in a fusion device is described fully by a distribution over three position and three speed coordinates, which is six dimensions in all. Reduced models drop some of these to make the problem affordable. Each reduction removes physics, and the errors from the removed physics can be hard to see in the answer.

A full six-dimensional grid solver would avoid those reductions. The problem is that the grid is huge, the phase-space structures are thin, and the method must keep positivity and conservation across the full range of speeds. Memory limits the resolution long before the arithmetic does.

The problem asks for a six-dimensional Vlasov solver on GPUs that resolves the linear wave benchmarks in three dimensions, conserves energy and particles, and runs a benchmark case in a few days on one node.

## Why it matters

Theorists need a full kinetic reference against which to test the reduced models used in turbulence and heating codes. On day one, a group could check a reduced model on a case where the full kinetic answer is known.

## The benchmark

Status: **needed**.

The reference is the analytic or full-kinetic dispersion relation for a set of three-dimensional magnetized wave benchmarks. A held-out wave case with a different field direction is generated after the solver is frozen. The harness reports the frequency and damping errors and the conservation over the run, and times one benchmark run on one 8-GPU node.

## What exists today

Six-dimensional Vlasov solvers exist in a few research settings, usually for reduced geometries or at modest resolution. Particle-in-cell codes handle full six-dimensional problems and are widely used, but they carry noise. A grid-based six-dimensional solver for magnetized fusion plasma at useful resolution has not been established.

## Where to start

Start with a one-dimensional wave in a uniform magnetic field, and reproduce the analytic dispersion. Then move to the three-dimensional case with a field direction that tests the coupling. Check positivity and conservation at each step. Plan the memory use first, since it sets the grid resolution. Report the resolution needed for each benchmark and the memory used.

## What counts

A solver that meets the wave, conservation and timing targets on the held-out case meets the problem. Partial credit goes to a correct one-dimensional and two-dimensional solver, or one that matches the three-dimensional wave frequency but not the damping.
