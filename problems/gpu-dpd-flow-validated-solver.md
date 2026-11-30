---
id: gpu-dpd-flow-validated-solver
title: A GPU dissipative particle dynamics solver checked against flow theory
short: A fast graphics-card code for simulating soft, fluid-like blobs of particles, proven correct on simple flows before anyone trusts it.
field: soft-matter
tags:
- dpd
- gpu
- mesoscale
- validation
- polymer solutions
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could run many mesoscale flow studies of polymer solutions and blends on one workstation, with confidence that the flow physics is right.
target:
- metric: Poiseuille flow velocity profile error against the analytic parabola, 3D channel, one H100 GPU
  goal: ≤ 2 % of peak velocity
- metric: Measured shear viscosity against the reference DPD value at the same parameters, one H100 GPU
  goal: ≤ 3 % deviation
- metric: Wall time for 10⁷ particles for 10⁴ steps, one H100 GPU
  goal: ≤ 20 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: A single modern GPU and a few days of developer time to test against a reference DPD code. Full validation runs take a few GPU-hours.
starting_points:
- name: HOOMD-blue
  url: https://github.com/glotzerlab/hoomd-blue
  note: A GPU particle code that already supports DPD-style pair forces and makes a useful comparison point.
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Its DPD package is a trusted CPU reference for checking results.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Dissipative particle dynamics (DPD) is a coarse way to simulate fluids. Instead of single atoms, it moves soft blobs of many molecules at once. The blobs push on each other with a gentle force, and random noise plus a drag term keeps the temperature steady. This makes it possible to study flows that involve polymers, emulsions and blends over long times.

The method is simple on paper, but a fast version is hard to get right. Small errors in the random-force bookkeeping or in the time step quietly change the viscosity, and the result looks fine by eye. Many published DPD codes were tuned for one case and never checked across others.

The open task is a GPU code that is both fast and faithful. It should reproduce known flow results to a few percent, including plane Poiseuille flow in a channel and the bulk viscosity of a simple fluid. It should also run large systems in reasonable time on one card.

## Why it matters

Teams studying polymer solutions, membranes and printed inks use DPD to see how many molecules organise during flow. On day one, a trusted GPU solver lets them scan many shear rates and blend ratios overnight, instead of waiting weeks on a cluster.

## The benchmark

Status: **needed**.

Reference results come from the analytic Poiseuille solution and from a CPU DPD run in LAMMPS with the same parameters. Both are public and can be regenerated. The held-out part is a set of channel geometries and parameter sets the developers do not see until the code is frozen. The harness checks the velocity profile, the viscosity from a shear run, and the wall time on one H100 GPU.

## What exists today

HOOMD-blue and LAMMPS both support DPD on suitable hardware. They are well tested for common cases. The gap is a single, fully validated GPU DPD path with documented error bars across flow geometries and parameter ranges. Users still need to check results by hand for unusual settings.

## Where to start

Begin with the simplest case: a periodic box at equilibrium, then plane Poiseuille flow. Compare the velocity profile and the measured viscosity against the analytic and reference values. Use a standard set of DPD parameters, such as the Groot-Warren choice, so results can be compared across codes. Next, port the pair-force kernel to the GPU and check that the random forces keep the temperature correct. Only then move to larger systems and wall-time tests. Keep a regression suite so every change re-runs the flow checks.

## What counts

A code meets the target if it passes the velocity-profile, viscosity and wall-time lines together. Partial credit goes to a correct CPU version that passes the physics checks, and to a GPU version that passes them for one geometry.
