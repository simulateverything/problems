---
id: agn-thermal-feedback-overcooling
title: AGN thermal feedback that avoids overcooling
short: A way to heat gas near a black hole in a simulation so the heat does not vanish in the next step, which is a common failure of simple feedback rules.
field: cosmology
tags:
- agn
- feedback
- thermal-energy
- overcooling
- subgrid
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Simulations of galaxy growth could use black hole heating that works as intended, which would remove a known source of artificial cooling.
target:
- metric: Gas temperature near the black hole after heating vs a high-resolution reference run of the same event, measured on one 64-core CPU node
  goal: ≤ 20% difference
- metric: Stellar mass of galaxies above 10¹¹ solar masses vs observed galaxy catalogs, in a 50 Mpc box
  goal: within 0.2 dex
- metric: Overhead of the heating step relative to the hydrodynamics step, one 64-core CPU node
  goal: ≤ 3%
compute: A CPU cluster for the box runs and a small set of high-resolution event tests.
starting_points:
- name: IllustrisTNG
  url: https://www.tng-project.org
  note: A public simulation project whose black hole model is a standard reference for heating choices.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a black hole releases energy, the feedback heats the nearby gas. If the heat is added as a simple temperature rise, the gas in the cell cools very fast, because the cooling rate depends on density and temperature. The energy then disappears before it can push gas out of the galaxy. This is called overcooling.

Avoiding it usually means waiting for the heat to spread, or injecting it in a form that resists cooling for a set time. Both choices affect how strong the feedback looks in the final galaxies, and they interact with the accretion rule and the box resolution.

The ask: a thermal feedback rule that avoids overcooling, matches a high-resolution event, and gives the right stellar masses for massive galaxies in a 50 Mpc box.

## Why it matters

Black hole heating controls the gas content of massive galaxies. On day one, a team would run a set of massive galaxies with this rule and check how much gas they keep.

## The benchmark

Status: **needed**.

The reference is a high-resolution run of the same heating event that resolves the gas over the first few kiloparsecs. Test boxes use seeds chosen after the rule is frozen. Observed stellar masses come from public galaxy catalogs. The harness reports the temperature difference against the reference, the stellar mass offset in a 50 Mpc box, and the heating step overhead on one 64-core CPU node.

## What exists today

Thermal heating with a delay or a temporary cooling suppression is used in several large simulations. These choices reduce overcooling but are often set by matching a galaxy relation. Their effect on the gas near the black hole is less often tested against high-resolution events, and the dependence on box resolution is not always reported.

## Where to start

Set up a high-resolution event where a black hole deposits heat in a dense gas cell. Measure how fast the heat is lost under a simple injection, and then test a delayed or cooling-suppressed form. Compare the gas temperature after the event with the reference. Once one form matches the event, run a 50 Mpc box and check the stellar masses of massive galaxies. Measure the overhead of the step, and keep the rule simple.

## What counts

A solution meets the target when the temperature, stellar mass and overhead lines are all met. Partial credit goes to a rule that meets the temperature line for one event, or one that meets the stellar mass line with a larger temperature error.
