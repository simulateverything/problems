---
id: high-order-continuum-vlasov-maxwell-solver
title: High-order continuum Vlasov-Maxwell solver for magnetized plasmas
short: A solver that tracks the full distribution of particle speeds on a grid, with no sampling noise, for plasmas that carry their own electric and magnetic fields.
field: plasma
tags:
- vlasov
- continuum
- discontinuous galerkin
- kinetic
- maxwell
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Plasma instabilities and wave damping could be computed without the sampling noise that particle codes carry.
target:
- metric: Linear Landau damping rate of an electron plasma wave vs the analytic dispersion relation, benchmark cases, relative error
  goal: ≤ 0.5 %
- metric: Two-stream instability growth rate and saturated energy vs a particle-in-cell reference on the benchmark case, relative difference
  goal: ≤ 3 %
- metric: Wall time for one 2D-2V benchmark run to a fixed final time, one H100 GPU
  goal: ≤ 1 h
compute: Several hundred GPU-hours for the 2D-2V validation set, plus CPU time for particle-in-cell references.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A kinetic plasma is described by a distribution function that gives the number of particles at each position and speed. Its evolution follows the Vlasov equation, coupled to the electric and magnetic fields that the particles create. Particle-in-cell codes follow sample particles instead, which adds noise. A grid-based continuum method has no such noise, but the grid is large, since it spans both position and velocity.

The method must keep the distribution positive, conserve the particle number and energy, and resolve thin filaments that form in phase space. High-order discretizations do this well, but they are hard to make fast on a graphics processor, where the memory pattern matters.

The problem asks for a high-order continuum Vlasov-Maxwell solver on the GPU that matches the analytic damping and a particle-in-cell reference on standard benchmarks.

## Why it matters

Theorists studying wave damping and kinetic instabilities need noise-free solutions to check their theories. On day one, a group could run a damping benchmark with a known answer and then move to a harder case.

## The benchmark

Status: **needed**.

The reference includes the analytic Landau damping rate and a two-stream instability case checked against a particle-in-cell code. A held-out case with a different initial distribution is generated after the solver is frozen. The harness reports the damping error and the instability growth and saturation on that case, and times one 2D-2V run on one H100.

## What exists today

Continuum Vlasov solvers exist in a few research codes, mostly for one- and two-dimensional problems. Particle-in-cell codes are the main workhorse for magnetized plasma and are well checked, but they carry noise. Full 2D-2V continuum solvers with high-order accuracy on the GPU are not standard.

## Where to start

Start with the one-dimensional Landau damping test and reproduce the analytic rate. Then add the second velocity dimension and the magnetic field. Test the two-stream case against a particle-in-cell code. Check positivity and conservation at every step. Profile the phase-space update, since memory access usually limits it. Report the grid refinement study with the benchmark.

## What counts

A solver that meets the damping, instability and timing targets on the held-out case meets the problem. Partial credit goes to a correct one-dimensional solver, or one that matches the damping rate but not the saturated instability.
