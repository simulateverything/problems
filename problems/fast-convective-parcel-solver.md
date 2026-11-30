---
id: fast-convective-parcel-solver
title: A fast, robust solver for convective parcel calculations
short: A numerical routine that works out how much energy a rising parcel of air has, from a vertical profile of temperature and humidity.
field: climate
tags:
- cape
- parcel theory
- convection
- numerical methods
- vectorised code
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Models and forecast tools could evaluate convective energy at every grid point in every time step without slowing down.
target:
- metric: Convective available potential energy and level of free convection, against a high-accuracy integration (relative error)
  goal: ≤ 0.1 % for all profiles tested
- metric: Wall time for 10⁶ profiles with 60 levels each, one 64-core CPU node
  goal: ≤ 5 s
- metric: 'Pass or fail: no failure to converge on a set of hidden extreme profiles'
  goal: Pass
compute: Weeks of work on a laptop. Reference integrations are cheap.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Convective available potential energy, or CAPE, measures how much energy a parcel of air would gain by rising through a tilted profile of temperature and humidity. It tells forecasters how strong storms could be. It is also used inside convection schemes to decide how much a cloud is allowed to grow.

The calculation needs the parcel to rise, mix or stay, and it must find the level where it starts to rise by itself. Standard codes use iterative root-finding. These can fail on odd profiles, such as shallow inversions or very dry air, and they can be slow when run over millions of grid points.

This problem asks for a routine that gives the same answer as a high-accuracy integration, never fails to converge on realistic profiles, and runs fast when vectorised.

## Why it matters

Forecast offices and model developers would use it on day one to compute convective indices at every grid point. A fast, reliable routine would remove a common source of crashes and slow runs.

## The benchmark

Status: **needed**.

The reference is a high-accuracy numerical integration on a large set of atmospheric profiles from soundings and from model output. Some profiles are held back: the benchmark keepers generate a hidden set of extreme profiles after the routine is frozen. The harness reports the relative error on each quantity, counts failures on the hidden set and times 10⁶ profiles on one 64-core CPU node.

## What exists today

Standard CAPE codes are used in most weather and climate models. They are accurate for typical profiles but can fail when the root-finding does not converge, or when the profile has several layers of instability. Vectorised versions exist in several codes, but a robust and open routine that handles all extreme cases is less common.

## Where to start

Write a reference integration with a fine vertical step. Build a fast solver that brackets the level of free convection, then refines it with a safe bisection-style step. Handle inversions and dry layers explicitly. Test on a large set of soundings and on synthetic extreme profiles. Vectorise over profiles.

## What counts

Meets the target if all three lines pass on hidden profiles. Partial credit for a routine that is accurate and never fails but misses the time goal, or one that is fast but fails on a few extreme profiles.
