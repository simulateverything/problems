---
id: monte-carlo-r-process-uncertainty
title: Monte Carlo uncertainty propagation for r-process abundance patterns
short: A tool that shows how uncertain nuclear rates change the predicted heavy-element pattern, using many runs drawn from realistic rate ranges.
field: astrophysics
tags:
- uncertainty quantification
- monte carlo
- r-process
- nuclear rates
- nucleosynthesis
difficulty: 52
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could say which nuclear measurements would most reduce the uncertainty in the predicted heavy-element pattern, and could direct experiments and theory where they matter most.
target:
- metric: Coverage of experimental abundance ratios by the 90 % predicted intervals, for a set of held-out elements not used to tune the method
  goal: ≥ 85 %
- metric: Wall time for 10⁴ network runs with sampled rates, one 64-core CPU node
  goal: ≤ 24 hours
- metric: Accuracy of the sampling method against a brute-force run at reduced sample size, mean log error
  goal: ≤ 0.1 dex
compute: A full study needs ten thousand or more network runs, each sampling many rates at once. This is a large CPU job of several days on a small cluster.
starting_points:
- name: XNet
  url: https://github.com/starkiller-astro/XNet
  note: A public network code that can be called repeatedly with sampled rates.
- name: NNDC (National Nuclear Data Center)
  url: https://www.nndc.bnl.gov
  note: A source of public nuclear data, including masses and decay properties, for setting rate ranges.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The predicted pattern of heavy elements from the r-process depends on hundreds of nuclear reaction rates and masses. Many of these are not measured, or are measured only for a few nuclei far from stability. Each uncertain input moves the predicted pattern, and the combined effect is hard to judge by hand.

A common approach is to vary rates within their stated uncertainties, run the network many times, and see how the spread of outcomes compares with the data. This is slow with standard codes, and the sampling choices strongly affect the answer. Poor sampling can hide the rates that matter most.

The problem asks for a tool that propagates rate uncertainties through r-process networks in a way that is both fast and statistically honest. It should produce intervals with the right coverage, and it should identify which inputs drive the spread.

## Why it matters

Nuclear physicists use these intervals to decide which experiments are worth running. Astrophysicists use them to judge whether a model can explain the observed pattern, or whether the disagreement is within nuclear uncertainty.

## The benchmark

Status: **needed**.

Reference data are measured abundance ratios for heavy elements in old, metal-poor stars and in the solar system, taken from published compilations. A held-out set of elements, chosen by the benchmark keepers, is never used for tuning. Coverage is checked on those elements. The harness also compares the sampling method with a brute-force run at smaller sample size, and times the full study on the stated CPU node.

## What exists today

Monte Carlo studies of r-process rate uncertainty have been published with several codes. They show that a few rates dominate the spread, but the choice of uncertainty ranges and sampling methods varies, so results are hard to compare. Full studies are typically limited to a small number of samples, which leaves the tails of the distribution poorly sampled.

## Where to start

Collect the rate and mass uncertainties from published sources and write them as priors. Use a sampling method that handles correlated uncertainties, such as a Latin hypercube with a correlation step, and check it against a brute-force run at small size. Run the network at each sample and build intervals for the abundance ratios. Measure coverage on the held-out elements and adjust the method if it is too narrow or too wide. Report which rates explain most of the spread, using a simple sensitivity measure.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a method that meets the coverage line for a subset of elements, and to a validated ranking of the rates that drive the spread.
