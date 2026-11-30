---
id: laser-cross-beam-energy-transfer-code
title: Laser energy deposition code with cross-beam energy transfer
short: A fast code that tracks how laser beams deposit energy into a fusion target, including the energy that one beam steals from another.
field: plasma
tags:
- laser fusion
- ray tracing
- energy deposition
- cross-beam energy transfer
- plasma
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Target designers could set beam pointing and power for each shot from simulation, with the energy losses already counted.
target:
- metric: Absorbed laser fraction vs a full wave-based reference, benchmark target geometries
  goal: Within 2 percentage points
- metric: Energy transferred between crossing beams vs experimental measurements from published campaigns
  goal: Within 20% of measured transfer
- metric: Wall time for one shot geometry with 48 beams, one 32-core CPU node
  goal: ≤ 10 min
compute: Ray tracing through a target is cheap per ray, but many beams and many rays per beam add up. One shot takes minutes on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In laser fusion, dozens of beams hit a small target from many angles. Each beam deposits energy in the plasma around the target, and the way that energy is absorbed decides how well the capsule is driven. Crossing beams can also exchange energy, so one beam can lose power to another before it reaches the target.

Faithful answers need wave-based calculations of the plasma instabilities that cause this exchange. These are too costly for a shot design sweep. Ray-based codes are fast, but they must include the transfer in a form that matches experiments.

This problem asks for a ray-based code that predicts absorbed laser energy and the energy transferred between crossing beams. It must match a wave-based reference on absorption, and match measured transfer on published campaigns, with a run time that fits a design sweep.

## Why it matters

Target designers and laser facility teams need the absorbed energy for each shot before it is fired. On day one, a team would run the code on a set of planned beam configurations and pick the one that puts the most energy where it is needed.

## The benchmark

Status: **needed**.

Reference data are absorbed fractions from wave-based calculations on public target geometries, and transfer fractions from published experimental campaigns. A held-out set of beam configurations is generated with a fixed seed after the code is frozen, and each one is checked against the wave-based reference. Experimental cases are used only as a final check, never for tuning.

The harness reports absorption error, transfer error and wall time on one 32-core CPU node.

## What exists today

Ray-based codes for laser deposition and transfer exist in several laboratories, but most are closed or built for one facility. Wave-based codes are accurate but far too costly for shot sweeps. Honest status: the physics of transfer is well understood in outline, but a shared open code that matches both reference and measured data is not available.

## Where to start

Write a ray tracer through a simple target, and check absorption against analytic inverse-bremsstrahlung results. Add a reduced transfer model for crossing beams, using the gain formula from the literature as a starting point. Calibrate on the reference cases and test on held-out configurations. Report where the reduced model fails, especially near threshold.

## What counts

A code that meets the absorption and transfer targets on held-out configurations, and runs one 48-beam shot in ten minutes on one CPU node, meets the goal. Partial credit goes to a code that matches absorption alone, or that meets the transfer target on the published campaigns only.
