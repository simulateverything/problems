---
id: resolution-independent-supernova-feedback
title: Supernova momentum feedback that does not depend on resolution
short: A way to push gas out of galaxies with supernova blasts that gives the same result whether the simulation resolves the blast or not.
field: cosmology
tags:
- supernova
- feedback
- subgrid
- galaxies
- momentum
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Galaxy outflows could be trusted across resolutions, so simulations of galaxy growth would agree across codes.
target:
- metric: Momentum of an expanding blast vs the analytic momentum at the Sedov-Taylor stage, at three resolutions, one 64-core CPU node
  goal: ≤ 10% difference at each resolution
- metric: Stellar mass of galaxies with halo masses near 10¹² solar masses vs an observed galaxy stellar mass relation
  goal: within 0.2 dex
- metric: Wall time for a 100 Mpc box to z = 0, one 64-core CPU node
  goal: ≤ 1 month
compute: A CPU cluster for the main box and a set of high-resolution blast tests on a smaller allocation.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Supernovae push gas outward, and the push slows star formation in small galaxies. A simulation cannot resolve a supernova blast in a large box, so it puts the energy in as a subgrid event. A common choice injects energy, but the blast then cools before it has done the work, and the outcome depends on resolution.

Injecting momentum instead of energy gives a more stable push, but the amount must be set at each resolution using the expected blast. The blast's momentum depends on the gas density and on the stage of the blast, both of which change with the resolution.

The ask: a supernova feedback model that gives the right momentum at each resolution and reproduces the observed stellar mass of galaxies near 10¹² solar masses.

## Why it matters

Galaxy growth models depend on how strongly supernovae push gas out. On day one, a team would run a set of galaxy boxes with this feedback and compare their stellar masses with observations.

## The benchmark

Status: **needed**.

The analytic Sedov-Taylor momentum sets the reference for the blast test, and the observed stellar mass relation comes from public galaxy surveys. Test boxes use seeds chosen after the feedback model is frozen. The harness reports the momentum error at three resolutions, the stellar mass offset near 10¹² solar masses, and the wall time for a 100 Mpc box on one 64-core CPU node.

## What exists today

Momentum-based supernova feedback is used in several simulation codes. Its behaviour at different resolutions is checked in blast tests, but the link to galaxy-scale results is less often shown. Calibration is typically done at one resolution, and the stellar mass offset at other resolutions is reported in some papers only.

## Where to start

Set up the blast test in a small box and measure the momentum at the Sedov-Taylor stage for three resolutions. Adjust the injection rule until the momentum matches the analytic value at each one. Then run a galaxy box with the rule and compare the stellar masses near 10¹² solar masses with observations. Check the outcome at a second resolution, and report the change.

## What counts

A solution meets the target when the momentum, stellar mass and wall time lines are all met. Partial credit goes to a rule that meets the momentum line at all three resolutions, or one that meets the stellar mass line at a single resolution.
