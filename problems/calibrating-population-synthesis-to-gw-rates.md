---
id: calibrating-population-synthesis-to-gw-rates
title: Calibrating population synthesis physics to gravitational-wave merger rates
short: A statistical method that adjusts the rules of a binary population model until its predicted merger rates and masses match detections.
field: astrophysics
tags:
- population synthesis
- calibration
- gravitational waves
- merger rates
- bayesian inference
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Binary physics could be fitted to the full set of detections in one run, so that predictions for future detectors come from a model that matches the present catalogue.
target:
- metric: Predicted merger rate and chirp-mass distribution versus the published catalogue of detections, on a held-out subset of events
  goal: within the reported uncertainty for 80 % of bins
- metric: Coverage of withheld detection counts by the 90 % posterior predictive intervals, fraction inside
  goal: ≥ 85 %
- metric: Wall time for a full calibration with 10⁵ population model evaluations, one 64-core CPU node
  goal: ≤ 48 hours
compute: A full calibration needs many population synthesis runs at different settings, which is a CPU-cluster job of several days.
starting_points:
- name: COMPAS
  url: https://github.com/TeamCOMPAS/COMPAS
  note: An open population synthesis code that can serve as the forward model in the calibration.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Population synthesis models predict how many binary black holes and neutron stars merge, and what their masses are. Their predictions depend on many physics rules, including the mass transfer, the common envelope and the supernova kicks. These rules are uncertain, and the predictions differ widely from one choice to another.

Gravitational-wave detections now show the actual rates and mass distribution of mergers. The question is which rules are compatible with these data. Fitting them is hard, because each model evaluation is a large simulation, and the predictions depend on selection effects that must also be modelled.

The problem asks for a calibration method that fits population physics to detections, using a forward model that is fast enough to explore the settings. The results must come with uncertainties, and must predict withheld detections correctly.

## Why it matters

Stellar physicists use the fitted rules to judge which binary channels are realistic. Gravitational-wave teams use the calibrated predictions to plan searches and to interpret new detections.

## The benchmark

Status: **needed**.

Reference data are the published catalogue of detected mergers, with its rates and mass distributions. The benchmark keepers hold back a subset of events, chosen after the calibration method is frozen, and check the predictions on them. The harness reports the agreement with the withheld rates and mass bins, the coverage of withheld counts, and the time for the calibration on the stated CPU node.

## What exists today

Calibrations of population models to detections have been published by several groups, typically with a small number of settings varied. They show that current detections constrain some rules, but the results depend on the choice of forward model and selection function. Few studies test their predictions on withheld events or report coverage.

## Where to start

Choose a forward population model and a small set of physics settings to calibrate. Build the selection function using injected signals with the detection threshold. Use a sampler that handles the settings and the selection function together. Test the calibration on withheld events, and report which settings are constrained. Publish the calibration method, the code and the settings.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a calibration that meets the rate line for the chirp-mass distribution alone, and to a documented list of constrained settings.
