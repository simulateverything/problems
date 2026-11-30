---
id: crust-core-transition-calculator
title: A calculator for the crust-to-core transition in neutron stars
short: A tool that finds where the solid outer crust of a neutron star meets its liquid core, for a given model of dense matter.
field: nuclear
tags:
- neutron-stars
- crust
- phase-transition
- equation-of-state
- dense-matter
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Crust properties such as thermal conductivity and pulsar glitch models could be computed from the same dense-matter model that sets the star's mass and radius.
target:
- metric: Transition density and pressure vs a reference calculation for 50 fresh dense-matter models, mean relative error
  goal: ≤ 3 %
- metric: Crust thickness vs the reference for the same models, mean absolute error
  goal: ≤ 0.2 km
- metric: Wall time for 1000 dense-matter models, one 8-core CPU node
  goal: ≤ 2 h
- metric: 'Thermodynamic stability check: pass rate for the transition in all 50 models, with no unphysical phase mixing'
  goal: = 100 %
compute: A stability analysis of the dense-matter model at many densities, for each model. Light on compute per model.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A neutron star has a thin solid crust over a liquid core. The transition between the two depends on the nuclear forces, and it sets the crust thickness and the heat flow through the crust. The transition is found by checking where the matter becomes unstable to forming a denser phase. Many tools use simple approximations, and these disagree for some models. The ask is an open calculator that finds the transition from a stated dense-matter model, checks thermodynamic stability at each density, and reports the crust thickness with an error estimate. Its results must match a reference calculation for fresh models.

## Why it matters

Neutron star cooling and glitch modellers need the crust thickness and transition density for each dense-matter model. On day one, they run the calculator on their model and use the crust properties in a cooling or glitch model.

## The benchmark

Status: **needed**.

Reference values come from a published reference calculation of the transition for a set of dense-matter models, run on fresh models that benchmark keepers hold back as a blind set. The author does not see the reference values. The harness compares transition densities, crust thickness and stability on those models, and times the batch on an 8-core CPU node.

## What exists today

Crust-core transitions are computed with several methods in the literature, and the common approximations differ noticeably in some models. Few open tools give a documented stability check and an error estimate, and results are often reported without the method used.

## Where to start

Compute the energy per nucleon of the crust for one model using a simple cell model at a few densities. Locate the transition with a convexity check. Compare the result with the reference for two models. Then extend to the blind models, and add the stability check at each density.

## What counts

Meeting the target means passing all four lines on the blind models. Partial credit goes to a calculator that reports the transition density within 3 % for one model class.
