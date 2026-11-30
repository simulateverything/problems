---
id: lyman-alpha-mock-spectra-generator
title: Fast mock Lyman-alpha quasar spectra for survey-scale tests
short: A way to generate many realistic fake quasar spectra with the forest in them, so that surveys can test their analysis methods before the real data arrive.
field: cosmology
tags:
- lyman-alpha-forest
- mock-spectra
- quasars
- survey-tests
- intergalactic-medium
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Survey teams could check their continuum fitting and parameter pipelines on thousands of realistic mock sightlines, rather than a few hand-made ones.
target:
- metric: Flux power spectrum of the mock spectra, max relative difference against full hydrodynamical sightlines over the same redshift and k range, 100 sightlines
  goal: ≤ 3%
- metric: 'Throughput: mock sightlines per hour, one 64-core CPU node, with pixel size matched to a survey spectrograph'
  goal: ≥ 10 000 sightlines per hour
- metric: Probability distribution of flux values (one-point function), max difference from the reference sightlines in the central 90% range, 100 sightlines
  goal: ≤ 2%
compute: CPU work with a reference set of hydrodynamical sightlines. A few months of work for a strong engineer.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Quasar spectra are used to measure the gas between galaxies, but each spectrum is a single sightline through a very large and complicated volume. Surveys need thousands of spectra to measure the statistics of the forest, and they need to know how their methods respond to noise, continuum errors and sightline geometry.

Hydrodynamical sightlines are accurate, but costly to produce in large numbers. Fast mock methods build the transmitted flux from a density and temperature field, using a fitted relation, and they add noise that matches the instrument.

The problem asks for a mock generator that produces survey-like Lyman-alpha spectra, whose flux statistics match full hydrodynamical sightlines, and whose throughput makes thousands of mocks affordable.

## Why it matters

Survey teams and analysis developers would use it on day one. They can see whether their continuum fitting and power spectrum estimation return the input statistics, and fix problems before the real spectra are analysed.

## The benchmark

Status: **needed**.

Reference sightlines come from full hydrodynamical simulations at a fixed set of redshifts and thermal parameters, fixed before freezing. A held-out set of sightline configurations and thermal histories is chosen by the benchmark keepers after freezing. The harness compares the flux power, the one-point flux distribution and the throughput on one 64-core CPU node, with the pixel size of a survey spectrograph.

## What exists today

Fast mock methods for the forest, based on a fitted relation between the density field and the flux, are used in analysis work. They reproduce the flux power at the statistical level and are much faster than full simulations, but their agreement with the flux distribution in the tails and their handling of thermal history are less often checked. A general mock generator with a validated flux distribution is not yet standard.

## Where to start

Start with a lognormal density field and a fitted flux-density relation at one redshift, and compare its flux power with full hydrodynamical sightlines. Add the temperature dependence and then the redshift evolution. Check the one-point flux distribution. Add instrument noise at a survey pixel size, and measure throughput.

## What counts

Meets the target if all three lines pass on the held-out configurations. Partial credit for the flux power met at one redshift only, or for throughput met with the one-point distribution checked on one thermal history.
