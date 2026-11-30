---
id: massive-star-wind-mass-loss-model
title: Mass-loss rate model for hot massive-star winds
short: A fast way to predict how much gas a hot, massive star blows off into space, from its basic properties.
field: astrophysics
tags:
- stellar-winds
- massive-stars
- mass-loss
- radiative-driving
- non-lte
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Evolution models of massive stars could use wind rates that follow from physics, so predictions of which stars end as black holes or stripped stars would be less uncertain.
target:
- metric: Mass-loss rate vs full non-LTE wind models for O and B stars, 15 000–45 000 K, solar and low metallicity
  goal: ≤ 0.2 dex
- metric: Terminal wind velocity vs the same full models, relative error
  goal: ≤ 10%
- metric: Time to compute the wind for one star, one CPU core
  goal: ≤ 10 s
compute: A single wind solution takes a CPU core for seconds to minutes. Building a grid for population work takes a few CPU-days.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Hot, massive stars push gas away with their own light. Photons from the star absorb in many spectral lines, and each absorption gives the gas a small kick. The sum of these kicks drives a fast wind that carries away a large fraction of the star's mass over its life. Detailed wind models solve the radiation and the atomic populations together, and they reproduce observed spectra. They take hours to days per star. Evolution codes need the mass-loss rate for millions of model stars, so they use simple formulas that are fitted to a few cases. The task is to build a wind model that reproduces the detailed calculations across the range of O and B stars and metallicities, with a cost small enough for population work. The model should report where its formulas are not valid.

## Why it matters

Stellar population studies and the progenitors of gravitational-wave black holes depend on how much mass massive stars lose. A wind model that is right across metallicity changes which stars form black holes and which stay massive enough to explode.

## The benchmark

Status: **needed**.

The reference is a set of detailed non-LTE wind calculations for O and B stars at several metallicities, computed with the same stellar parameters. Test stars at parameters not used for calibration are chosen after the model is frozen. The harness reports the mass-loss rate and terminal speed errors against the reference, and the time for one star on one CPU core.

## What exists today

Widely used empirical and semi-empirical rates for hot-star winds match detailed calculations to about a factor of two at solar metallicity. The dependence on metallicity is less certain, and rates for weaker-wind stars are poorly constrained. Several detailed non-LTE codes exist, but they are too slow for population work.

## Where to start

Begin with one O star at solar metallicity. Compute the line-driven force from a set of strong resonance lines, using a published line list. Compare the mass-loss rate and terminal speed with a detailed calculation. Extend to more lines and to other stellar temperatures, then to lower metallicity.

## What counts

Meeting the target means matching the detailed mass-loss rates to 0.2 dex and terminal speeds to 10%, with one star in ten seconds on one CPU core. Partial credit goes to a model that meets the target at solar metallicity only, or one that gets the mass-loss rate right but not the terminal speed.
