---
id: glass-initial-particle-loads
title: Low-noise particle loads from glass starting states
short: A way to lay out the starting particles of a simulation so they look smooth at first, which cuts the random noise that otherwise shows up in results.
field: cosmology
tags:
- initial-conditions
- glass
- shot-noise
- n-body
- cosmology
difficulty: 21
benchmark: needed
status: open
reviewed: false
unlocks: Small boxes would give cleaner clustering measurements, so fewer runs are needed to reach the same error bar.
target:
- metric: Shot noise in the matter power spectrum at k between 0.05 and 0.5 (h/Mpc), measured on one 64-core CPU node against the analytic Poisson level
  goal: ≤ 5% excess over Poisson
- metric: Time to build initial conditions for 1024³ particles, one 64-core CPU node
  goal: ≤ 10 min
- metric: Growth of the density field at z = 0 vs a reference run with random starting particles, large scales
  goal: ≤ 0.5% difference
compute: A CPU node for the main tests. Development needs a set of small boxes built both ways.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Every simulation starts from a set of particles that is meant to represent a smooth, nearly uniform universe. Random placement of these particles adds noise. The noise is visible as extra clustering on small scales, and it biases measurements of the matter power spectrum in small boxes.

A glass is a particle arrangement that looks random but has very little large-scale clustering. Starting from a glass, and then displacing the particles according to the initial density field, gives much less noise. The method needs care: the glass must be relaxed, and the displacement must not reintroduce noise at the grid scale.

The ask: a method to build starting particles from a glass, with noise measured against the Poisson level, at a cost that is small compared with the run.

## Why it matters

Teams that run many small boxes to estimate covariances need low noise per box. On day one, a group would generate a suite of starting states using this method and check their noise against the random ones.

## The benchmark

Status: **needed**.

The reference is a set of boxes with random starting particles, built with fixed seeds on the same CPU node. Test boxes use seeds chosen after the method is frozen. The harness measures the shot noise excess above the Poisson level, the time to build 1024³ initial conditions, and the density growth at z = 0 against the reference.

## What exists today

Glass starting states are used in several cosmology codes and have been studied in the literature. Most codes build them with a fixed recipe, and the relaxation step is often stopped early for speed. The effect of the relaxation length on large-scale growth is not always tested. Users with small boxes often accept a higher noise level rather than tune the recipe.

## Where to start

Start with a relaxed glass built by a standard method, and check its large-scale structure. Displace the particles with a Zel'dovich-type step and measure the noise at several scales. Vary the relaxation length and find where the noise stops falling. Record the growth at z = 0 against the reference to confirm that the lower noise does not bias large scales. Write the recipe so it can be run on a laptop CPU.

## What counts

A solution meets the target when the noise, time and growth lines are all met on the stated hardware. Partial credit goes to a recipe that meets the noise line for boxes above 512³, or one that meets the growth line with a higher noise level.
