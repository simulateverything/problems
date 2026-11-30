---
id: spherical-collapse-modified-gravity-solver
title: Spherical collapse solver for modified gravity and dark energy
short: A fast code that follows how a uniform blob of matter collapses into a bound object, for many modified-gravity and dark-energy models.
field: cosmology
tags:
- spherical-collapse
- halo-mass-function
- modified-gravity
- dark-energy
- ode
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Halo mass functions, which connect theory to cluster counts, could be computed for any model in the family without special cases.
target:
- metric: Collapse redshift and virial overdensity for each model, compared with a high-resolution ODE reference, over a grid of 100 models, max relative difference
  goal: ≤ 0.1%
- metric: Wall time for the full collapse table for one model, one laptop CPU core
  goal: ≤ 0.5 s
- metric: Agreement with the exact ΛCDM and wCDM spherical collapse results, max relative difference in the linear collapse threshold
  goal: ≤ 0.01%
compute: A laptop CPU is enough. A few weeks of work for a strong engineer.
starting_points:
- name: CLASS
  url: https://github.com/lesgourg/class_public
  note: Provides the background expansion history that the collapse model needs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A spherical overdensity, a uniform blob of matter slightly denser than its surroundings, grows and eventually collapses into a bound object. The collapse time and the density at collapse set how many clusters of each mass form. This calculation is the basis of the halo mass function, which links cosmology to cluster counts.

For standard models, the collapse can be computed with one equation for the radius of the blob. Modified gravity and dark energy change the force on the blob, and in some models the equation depends on scale and on the local density, so the standard formulas no longer apply.

The problem asks for a fast solver for the spherical collapse in a wide class of models, giving the collapse redshift and the linear threshold, checked against exact results where those exist.

## Why it matters

Cosmologists predicting cluster counts from dark energy or modified gravity would use it on day one. Each cluster-count forecast needs this calculation for every model, and the solver makes those scans cheap.

## The benchmark

Status: **needed**.

Reference values come from a high-resolution numerical integration of the collapse equation, and from exact results for ΛCDM and constant equation-of-state models. The models are a grid chosen before freezing. A held-out set of models with new dark energy and gravity parameters is chosen by the benchmark keepers after freezing. The harness compares collapse redshift, virial overdensity and the linear threshold, and times one model on one laptop CPU core.

## What exists today

Standard spherical collapse calculations for ΛCDM and wCDM are well established, and public tools compute them. Extensions to modified gravity exist in research papers, usually for a specific model, and are not always packaged in a common code. A solver that covers the family with a check against the exact limits is not yet a standard tool.

## Where to start

Start with the ΛCDM spherical collapse and check it against the known linear threshold. Add the constant equation of state, and test again against the exact wCDM result. Then add a modified gravity force law with a scale-dependent coupling, and check the limit where it reduces to GR. Produce the collapse table for a grid of models, and compare with a high-resolution integration.

## What counts

Meets the target if all three lines pass on the held-out models. Partial credit for ΛCDM and wCDM only, or for collapse redshift accurate without the linear threshold.
