---
id: foam-drainage-thin-film-solver
title: A fast solver for liquid draining out of a foam
short: A computer model of how liquid drains down through a foam, which sets how quickly the foam goes flat.
field: soft-matter
tags:
- foam
- drainage
- thin-film
- lubrication
- surfactant
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Foam formulators could test a new surfactant recipe on a computer and see how fast it drains before they pour a batch.
target:
- metric: Liquid fraction versus height after 1 hour of drainage, against a trusted finite-volume solution of the same lubrication model on a fine grid, relative error, one 8-core CPU node
  goal: ≤ 2 %
- metric: Time to drain half of the free liquid, against published drainage measurements for a common surfactant foam
  goal: Within 15 % of the measured value
- metric: Wall time for a 10 cm tall foam column over 1 hour of drainage, one 8-core CPU node
  goal: ≤ 60 s
compute: One 8-core CPU node. A single run takes well under a minute, and a parameter sweep is a few hundred runs. The main work is the numerical method, not the compute.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A foam is a mass of gas bubbles separated by thin liquid films. Over time, liquid flows down through the network of channels between the bubbles. This drainage makes the films thin, and once they are thin enough they can rupture, so the foam collapses. How fast this happens depends on the surfactant, the molecules that stabilise the films, and on how the surfaces resist flow.

The standard model is a set of lubrication equations for the liquid in the channels, coupled to the film thickness and to the surface properties. It is simple on paper but stiff and sensitive to boundary conditions at the bubble surfaces. Research codes solve it for one set of conditions, and most engineers instead rely on rules of thumb.

The ask is a reusable, validated solver that takes a surfactant description and a column geometry and returns the liquid fraction over time. It should agree with a trusted reference solver and reproduce measured drainage curves for common surfactants.

## Why it matters

Food, cosmetic and cleaning-product formulators would use it on day one to judge whether a foam will stay wet long enough to be useful. It cuts the number of test pours needed to choose a surfactant and a foaming process.

## The benchmark

Status: **needed**.

The reference is a trusted finite-volume code for the same lubrication model, run on a fine grid for 50 random parameter sets. The 50 sets are generated after the solver is frozen, so they cannot be used for tuning. A second check compares the predicted half-drainage time with published drainage measurements for a few common surfactant solutions. The harness reports the relative error in the liquid-fraction profile and the wall time on the reference CPU node.

## What exists today

Most practical work uses simple empirical drainage laws, which are fast but fail when the surfactant changes. Research codes solve the full thin-film equations, but they are usually tuned to one system and are rarely packaged for reuse. Few open tools cover drainage with surface elasticity across a range of surfactants. The honest gap is in validation and packaging, not in the basic equations.

## Where to start

Begin with the one-dimensional lubrication equations for a vertical column, with the liquid channels treated as the main pathway for flow. Use an implicit finite-volume scheme with a compiled core, and write the surfactant law as a separate, swappable function. Check the solver against the reference code on a few easy cases before tuning anything. Fit the surface mobility to a small set of drainage curves, and keep the rest for the blind test.

## What counts

A solver that meets all three lines earns full credit. Partial credit goes to a correct solver for a fixed surfactant law that meets the accuracy line, or to a validated run that is accurate but misses the timing line.
