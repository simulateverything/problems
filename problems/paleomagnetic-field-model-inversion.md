---
id: paleomagnetic-field-model-inversion
title: Inversion of paleomagnetic records into field models
short: A tool that rebuilds the shape of Earth's past magnetic field from sparse, noisy measurements in old rocks.
field: earth
tags:
- paleomagnetism
- inverse-problem
- geomagnetism
- spherical-harmonics
- regularisation
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Geophysicists could produce a new field model for any past interval with honest error bars, and test core models against it within days.
target:
- metric: Recovered dipole moment and axis vs. known values in synthetic archives with realistic sampling and noise, relative error
  goal: ≤ 10 %
- metric: Share of true field values inside their 90 % intervals, at hidden sites in synthetic tests
  goal: ≥ 85 %
- metric: Wall time for a 10⁴-year model with 50 spherical-harmonic degrees, one 8-core laptop CPU
  goal: ≤ 30 min
compute: The inversion is a regularised linear or weakly non-linear fit. Most of the cost comes from sampling uncertainty, so an attempt runs on a laptop.
starting_points:
- name: SHTOOLS
  url: https://github.com/SHTOOLS/SHTOOLS
  note: Spherical-harmonic routines used to build and evaluate field models.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Rocks record the direction and strength of Earth's magnetic field when they formed. Samples from lava flows, sediments and archaeological objects give snapshots of the past field, scattered in time and place. From these snapshots, researchers build global models of the field, written as spherical harmonics, to show how it has changed.

The inversion is ill-posed. Sites are unevenly spread, ages are uncertain, and samples are noisy. Standard methods use smoothing or priors chosen by hand, and those choices can change the apparent shape and strength of the field. Uncertainty estimates are often missing or too narrow.

The ask is an inversion tool that takes a paleomagnetic dataset with ages and errors, and returns a field model with calibrated uncertainty, including the dipole moment through time. It must recover known fields from synthetic records with realistic sampling.

## Why it matters

Geophysicists studying the long-term behaviour of the core use these models, and so do archaeologists who date objects by their magnetic signature. On day one they would compare a new dataset with an existing field model, to see whether the dipole moment changed.

## The benchmark

Status: **needed**.

Synthetic datasets are built by sampling known field models the way a real archive would be, with realistic age errors and site distributions. A hidden set of these is kept by the benchmark keepers. The harness runs the inversion and reports the error in dipole moment and axis, and the coverage of the 90 % intervals at held-out sites. Speed is measured on one 8-core laptop CPU.

## What exists today

Global field models built from paleomagnetic data are published for the last several thousand years, and for longer spans at coarser detail. They use regularisation chosen by experts, and their uncertainty estimates are not always tested on synthetic data at realistic sampling. The reliability of the models across time is therefore hard to judge.

## Where to start

Set up the spherical-harmonic basis and the linear forward operator for site-averaged directions and intensities. Add a time-smoothing prior, with its hyperparameter chosen by cross-validation. Build synthetic archives from a known field, and check coverage before using real data. Report the chosen prior and its effect on the dipole moment.

## What counts

The target is met when the inversion passes the accuracy, coverage and runtime lines on the withheld archives. Partial credit goes to a forward operator checked against known fields, and to an inversion that recovers the dipole moment in one time window.
