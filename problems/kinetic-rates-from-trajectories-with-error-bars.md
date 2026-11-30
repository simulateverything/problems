---
id: kinetic-rates-from-trajectories-with-error-bars
title: Transition rates from simulations, with error bars that hold up
short: A method that turns many simulation trajectories into rates of change between protein states, with error bars that are honest about how little the data may show.
field: biology
tags:
- kinetics
- transition rates
- uncertainty
- markov model
- trajectory analysis
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Rates for protein changes could be reported with trustworthy error bars, so that a predicted rate can be compared with an experimental one without guesswork.
target:
- metric: Coverage of the 95% error interval vs known rates in synthetic Markov chains with rates spanning 3 orders of magnitude, 200 held-out chains
  goal: between 0.92 and 0.98
- metric: Agreement of the estimated rate with the true rate, same chains, median relative error
  goal: ≤ 20%
- metric: Wall time for 1,000 trajectories of 1 µs each, one 16-core CPU node
  goal: ≤ 10 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: Engineering work for a few months. Testing uses synthetic chains and stored trajectories, so it runs on a CPU node.
starting_points:
- name: PyEMMA
  url: https://github.com/markovmodel/PyEMMA
  note: Provides Markov model estimation and uncertainty tools to build on.
- name: MSMBuilder
  url: https://github.com/msmbuilder/msmbuilder
  note: A reference workflow for building kinetic models from trajectories.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Simulations of a protein show many jumps between its states, and from these one can estimate how fast each jump happens. The estimate is useful only if its error bar is right. Many reported rates have bars that look narrow, but the true uncertainty is larger, because consecutive frames in a trajectory are correlated.

The difficulty is that the data is not independent. A long trajectory may contain only a few real transitions, and a model built on it can look precise while missing a slow state. Bootstrapping the frames naively gives bars that are too small.

The task is to build an open rate estimator with error bars that cover the true rate at the stated level on synthetic data with known answers, and that behaves well on real trajectories.

## Why it matters

Biophysicists and drug designers who need to compare a simulated rate with an experimental one, or to decide whether a state change is fast enough to matter. They use it on day one to report kinetics that can be defended.

## The benchmark

Status: **needed**.

Use synthetic Markov chains with known rates, which are fixed before the estimator is written, and hold out a set of chains not used in development. Compute the 95% error interval for each rate and count how often it covers the true value. Time 1,000 trajectories of one microsecond each on one 16-core CPU node.

## What exists today

Markov model packages report rates and uncertainty estimates, and several approaches account for the correlation between frames. Their coverage on rare or slow transitions is less well documented, and the bars can be too narrow when transitions are few. Open tools with checked coverage on synthetic chains are fewer.

## Where to start

Build a set of synthetic chains with rates spanning several orders of magnitude, and check the current error bars on them first. Use a block bootstrap that respects the trajectory correlation, and tune the block length on a calibration set. Test the coverage on held-out chains, and report the rates where the coverage fails. Apply the method to real trajectories only after it passes the synthetic test.

## What counts

Meeting all targets earns full credit. Partial credit goes to an estimator that meets the coverage target on held-out chains, even if the relative error target is missed.
