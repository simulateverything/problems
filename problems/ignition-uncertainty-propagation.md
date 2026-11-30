---
id: ignition-uncertainty-propagation
title: Uncertainty ranges for ignition predictions from rate uncertainties
short: Shows how much the uncertain rate constants in a combustion mechanism affect its ignition predictions, and which rates matter most.
field: chemistry
tags:
- uncertainty-quantification
- ignition
- combustion
- kinetics
- sensitivity
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Modellers could report a prediction with an honest error bar, and experimentalists could see which measurement would reduce the uncertainty most.
target:
- metric: Fraction of measured ignition delays on held-out conditions that fall inside the predicted 95% range
  goal: ≥ 90%
- metric: Width of the predicted 95% range for ignition delay, held-out conditions, compared with the measured scatter
  goal: No wider than 2× the measured scatter
- metric: Wall time for an uncertainty analysis of a 100-species mechanism over 1,000 samples, one 32-core CPU node
  goal: ≤ 1 day
compute: Each sample of rate constants needs one ignition simulation. A thousand samples on a CPU node is a day-scale run for a medium-sized mechanism.
starting_points:
- name: Cantera
  url: https://github.com/Cantera/cantera
  note: Open-source kinetics toolkit that runs the ignition simulations for each sample.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A combustion mechanism is built from many rate constants, and many of them are known only to within a factor of two or more. A prediction of ignition delay therefore carries an uncertainty that is rarely reported. Without it, a model can look more precise than the data justify.

Propagating rate uncertainties through a mechanism is possible, but it needs many simulations and a sensible way to sample the uncertain parameters. Correlations between rates make it harder, because changing one rate often changes others that share a pathway.

The task is to build an uncertainty analysis that gives ignition delay ranges for a mechanism, with the ranges checked against measured ignition delays on held-out conditions.

## Why it matters

Mechanism developers and engine modellers would use it on day one to report honest error bars and to rank which rates need better measurements. It also tells an experimentalist which ignition condition is most informative.

## The benchmark

Status: **needed**.

Reference data are measured ignition delays from published shock-tube and rapid-compression experiments. The benchmark keepers hold out conditions not used when setting the rate uncertainties. The harness reports coverage of the predicted range and its width on the stated CPU node, and it checks that results are stable when the sample count is raised.

## What exists today

Uncertainty analyses for ignition are done in research groups for specific mechanisms, usually with independent sampling of rates. Correlated sampling and automated pipelines are less common. Few open tools report calibrated ranges and check them on held-out conditions.

## Where to start

Start with a small mechanism whose rate uncertainties are published or estimated. Sample the rate constants, run ignition simulations, and build a range for each condition. Check coverage against measured ignition delays. Then add correlations between rates that share a pathway, and test whether coverage improves. Record the sample count needed for stable ranges.

## What counts

Meets the target if the coverage and width lines both hold on held-out conditions. Partial credit goes to an analysis that gives calibrated ranges for a single fuel, with the fuel named.
