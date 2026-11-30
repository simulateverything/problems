---
id: nuclear-data-uncertainty-core-kinetics
title: Nuclear data uncertainty propagation for reactor kinetics parameters
short: A tool that shows how uncertain nuclear data propagate into the kinetic parameters that govern how a reactor responds to change.
field: nuclear
tags:
- neutronics
- uncertainty
- kinetics
- nuclear-data
- reactor-core
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Reactor safety analysts could state the uncertainty in control and safety margins from the data they use, rather than from fixed conservative factors.
target:
- metric: Predicted spread of the effective delayed neutron fraction vs a full Monte Carlo sampling reference on 5 fresh core models, relative difference in standard deviation
  goal: ≤ 5 %
- metric: Predicted spread of the prompt neutron lifetime vs the same reference, relative difference in standard deviation
  goal: ≤ 5 %
- metric: Wall time for the uncertainty study of one core model with 500 sampled data sets, one H100 GPU plus one 64-core CPU node
  goal: ≤ 12 h
- metric: Coverage of measured critical experiment kinetic data by the predicted interval, blind set of 10 experiments
  goal: ≥ 9 of 10 inside
compute: Hundreds of sampled nuclear data sets, each needing a neutronics solve for the kinetic parameters. Requires a fast neutronics solver.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Reactors respond to change at a rate set by a few kinetic parameters, such as the effective delayed neutron fraction and the prompt neutron lifetime. Their values come from nuclear data, and the data have uncertainties. Safety margins are often set with fixed conservative factors, because a full study is slow. Sampling the data and rerunning the core for each sample gives the true spread, but each run takes time. The ask is an open tool that propagates nuclear data uncertainty into these parameters, checks the result against a full sampling study, and reports how well the spread covers measured kinetic data.

## Why it matters

Reactor safety analysts set control limits from the kinetic parameters. On day one, an analyst runs the study for a core and replaces a fixed safety factor with a computed uncertainty band.

## The benchmark

Status: **needed**.

Reference values come from a full Monte Carlo sampling study of the kinetic parameters on five fresh core models, run with an established code. Ten measured critical experiments form a blind, held-out set kept by benchmark keepers, and the author never sees their kinetic data. The harness compares the spreads and interval coverage, and times one study on the reference hardware.

## What exists today

Monte Carlo sampling studies of kinetic parameters are published for several core types, and sensitivity methods are used to estimate the spread quickly. Sensitivity methods can miss effects that sampling captures, and few open tools combine the two with a coverage test.

## Where to start

Start with a small core model and a single nuclear data quantity. Sample it 100 times, and measure the spread of the delayed neutron fraction. Compare with a sensitivity estimate. Then sample all the relevant quantities, and check the spread against the full sampling reference on two core models.

## What counts

Meeting the target means passing all four lines on the blind experiments. Partial credit goes to a tool that matches the full sampling spread of the delayed neutron fraction within 10 % on two core models.
