---
id: hybrid-kinetic-fluid-coupling-drift-kinetic
title: Hybrid kinetic-fluid coupling for drift-kinetic plasma simulations
short: A method that treats the fast particles with full kinetics and the bulk plasma as a fluid, joined in one simulation, without spurious heating at the interface.
field: plasma
tags:
- hybrid
- kinetic
- fluid
- drift kinetic
- coupling
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Fast-particle and bulk-plasma physics could be studied together, with the fast particles resolved and the cost kept at fluid level elsewhere.
target:
- metric: Energy conservation across the kinetic-fluid interface over a long benchmark run, relative error
  goal: ≤ 1 %
- metric: Fast-particle and bulk-plasma responses (for example, wave frequency and damping) vs a full kinetic reference, benchmark cases, relative error
  goal: ≤ 5 %
- metric: Wall time for one coupled benchmark run, one 8-GPU node
  goal: ≤ 24 h
compute: Many thousands of GPU-hours for development and validation, because each coupled run needs a kinetic region and a fluid region.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some particles in a plasma need a kinetic description, because their speeds matter, and the bulk of the plasma is well described as a fluid. Solving everything kinetically is too costly. Solving everything as a fluid loses the physics of the fast particles. A hybrid method uses each description where it is needed, and joins them.

The join is the hard part. The two descriptions exchange particles, momentum and energy at the interface, and small errors there can create false heating or drain energy from the system. Many hybrid methods have shown such errors in long runs.

The problem asks for a hybrid kinetic-fluid method that conserves energy across the interface, and reproduces the wave responses of a full kinetic reference on benchmark cases.

## Why it matters

Theorists studying fast-particle waves and their effect on the bulk plasma need both descriptions in one run. On day one, a group could simulate a fast-particle instability with the bulk plasma included, rather than fixing its effect by hand.

## The benchmark

Status: **needed**.

The reference is a full kinetic calculation of the benchmark cases, with wave frequency and damping from a full dispersion calculation. A held-out case with different fast-particle content is generated after the method is frozen. The harness checks energy conservation over a long run and compares the wave responses on that case, and times one coupled run on one 8-GPU node.

## What exists today

Hybrid kinetic-fluid codes exist in several fields, including plasma and astrophysics. They are used in fusion studies of fast particles, but the interface treatment is often specific to one code. Long-run energy conservation is a known issue, and checks across a range of fast-particle conditions are limited.

## Where to start

Start with a simple case where the kinetic region is a small population, and check the wave frequency against the full kinetic result. Then test the energy balance over a long run, and fix any drift at the interface before adding complexity. Profile the particle exchange across the interface. Report the interface treatment used, and how the energy error changes with the run length.

## What counts

A method that meets the energy, wave response and timing targets on the held-out case meets the problem. Partial credit goes to a method that matches the wave frequency but drifts in energy over a long run, or one that conserves energy but is validated only on a single case.
