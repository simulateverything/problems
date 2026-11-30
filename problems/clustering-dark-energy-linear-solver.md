---
id: clustering-dark-energy-linear-solver
title: Linear solver for clustering dark energy with general sound speed
short: A fast linear-theory code for dark energy that can clump like matter, covering the full range of its allowed properties.
field: cosmology
tags:
- dark-energy
- linear-perturbations
- sound-speed
- boltzmann
- cosmology
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Surveys that test dark energy could cover models that clump, which the standard fits leave out, without writing a new solver for each one.
target:
- metric: Max relative difference in C_ℓ^TT, C_ℓ^φφ and the linear matter power spectrum against a high-precision reference solver, over a grid of equation of state and sound speed values, computed on one 64-core CPU node
  goal: ≤ 0.1%
- metric: Wall time for one model with clustering dark energy as a fraction of the reference, one 64-core CPU node
  goal: ≤ 1.5
- metric: 'Stability: fraction of 10⁴ random models over the allowed parameter range for which the solver returns a non-finite or unstable result, one 64-core CPU node'
  goal: ≤ 0.01%
compute: CPU work with an existing Boltzmann code as reference. A few months of engineering.
starting_points:
- name: CLASS
  url: https://github.com/lesgourg/class_public
  note: Includes dark energy fluid models that serve as the reference.
- name: hi_class
  url: https://github.com/miguelzuma/hi_class_public
  note: Extends CLASS to modified models with a scalar field.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Dark energy is the name for whatever makes the expansion of the universe speed up. The simplest model has a constant equation of state and does not clump. Many models of dark energy have an equation of state that changes with time, and some allow the dark energy to clump like matter, which depends on its sound speed.

A linear solver for these models has to track both the background expansion and the perturbations of the dark energy fluid. The sound speed can be very small or very different from the speed of light, which makes the equations stiff and sometimes unstable at certain values.

The problem asks for a solver that handles the full range of equation of state and sound speed, gives the CMB and matter spectra to high precision, and reports clearly when a model is unstable rather than returning a wrong answer.

## Why it matters

Dark energy theorists and survey analysts testing the nature of dark energy would use it on day one. They need to know whether a clustering model fits the data, and this solver lets them check that across the whole parameter range.

## The benchmark

Status: **needed**.

Reference answers come from a high-precision Boltzmann solver run at tight settings, over a grid of equation of state and sound speed values chosen before freezing. A held-out set of random points across the allowed range is chosen by the benchmark keepers after freezing. The harness compares the spectra with the reference and counts unstable or non-finite outputs. Timings are measured on one 64-core CPU node.

## What exists today

CLASS and hi_class solve for dark energy with a constant or time-varying equation of state and some clustering options, and they are widely used. Solvers for a general sound speed exist in research form, but they can be slow or fragile when the sound speed is small. Coverage of the full allowed range with a checked error is incomplete, and the instability region is not always reported.

## Where to start

Start with the constant-equation-of-state fluid in CLASS, and reproduce its output for a few clustering values. Add the time-varying equation of state with the standard parametrization, and compare each step. Then test the sound speed over its full range, using an implicit integrator at early times. Flag each model where the solver reports a dangerous instability, and document those regions.

## What counts

Meets the target if all three lines pass on the held-out set. Partial credit for accurate spectra with stability reported for a subset of the range, or for correct clustering at fixed sound speed only.
