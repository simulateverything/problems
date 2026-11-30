---
id: synthetic-interferometry-polarimetry-code
title: Open synthetic interferometry and polarimetry code
short: An open code that turns a simulated plasma into the phase shifts that laser interferometers and polarimeters would measure.
field: plasma
tags:
- synthetic diagnostic
- interferometry
- polarimetry
- tokamak
- plasma density
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Simulations could be compared with the density and current measurements on any machine, using the same signals the instruments see.
target:
- metric: Line-integrated phase shift vs an analytic ray-tracing reference, benchmark plasma profiles
  goal: Within 1%
- metric: Faraday rotation angle vs a full polarization reference, held-out profiles
  goal: Within 2%
- metric: Wall time for one synthetic chord set on a 3D grid, one laptop CPU
  goal: ≤ 10 s
compute: Integrating along a few dozen chords through a gridded plasma is light. Synthetic signals for a full time series take minutes on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Interferometers and polarimeters measure how a laser beam changes as it passes through a plasma. The phase shift and the polarization rotation are whole-path integrals of the density and the magnetic field. Models compared with these measurements must produce the same integrals, or the comparison is unfair.

The computation itself is well known, but it is often done in private codes, with their own choices of beam paths and refraction. Small differences in the setup can change the result enough to hide a real discrepancy.

This problem asks for an open code that computes the synthetic phase shift and rotation for a set of chords, including refraction, from a simulated plasma. It must match analytic and full-polarization references on held-out profiles.

## Why it matters

Plasma modelling teams compare their simulations with interferometer data on every shot. On day one, a team would run the code on a simulated discharge and check whether its line densities match the measured ones on the same chords.

## The benchmark

Status: **needed**.

Reference data are phase shifts from analytic ray tracing on simple profiles, and rotation angles from a full polarization calculation on public profiles. A held-out set of profiles is generated with a fixed seed after the code is frozen, and each one is checked against the reference calculation. Chord geometry comes from public machine descriptions.

The harness reports phase and rotation error and wall time on one laptop CPU.

## What exists today

Synthetic interferometry is done in many laboratories with in-house codes, and the basic integrals are standard. Open tools for the full set of diagnostics on one framework are limited. Honest status: the methods are established, but a shared, open code with checked refraction and polarization is not yet common.

## Where to start

Write the line integral of density for a straight-chord interferometer and check it on a uniform slab. Add refraction with ray tracing for steep gradients, and then the Faraday rotation with the magnetic field. Test on held-out profiles against the reference, and report where refraction changes the result by more than the tolerance.

## What counts

A code that meets the phase and rotation targets on held-out profiles and runs a chord set in ten seconds on a laptop meets the goal. Partial credit goes to a code that matches the phase shift without refraction and rotation.
