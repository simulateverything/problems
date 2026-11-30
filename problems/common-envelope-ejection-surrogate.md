---
id: common-envelope-ejection-surrogate
title: Surrogate for the common-envelope phase from detailed 3D simulations
short: A fast rule for how much of a star's envelope is thrown off when a companion spirals inside it, calibrated against detailed three-dimensional simulations.
field: astrophysics
tags:
- common envelope
- binary stars
- surrogate
- hydrodynamics
- population synthesis
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Population studies could use a physically calibrated envelope-ejection rule in place of a free parameter, and the merger rates they predict would have a traceable physics basis.
target:
- metric: Fraction of envelope ejected versus detailed three-dimensional simulations on a held-out set of stellar models, mean absolute error
  goal: ≤ 0.1
- metric: Final orbital separation versus the same held-out simulations, mean log10 error
  goal: ≤ 0.2 dex
- metric: Evaluation time per binary, one CPU core
  goal: ≤ 1 ms
compute: Generating the calibration set needs a few hundred three-dimensional hydrodynamic runs, each taking days on a GPU or CPU cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a star swells up and its companion is inside its outer layers, the two spiral together in a phase called common envelope. The orbit shrinks, and the energy released must throw off the envelope if the binary is to survive. This phase decides whether many merging compact-object binaries exist at all.

The outcome is set by how the orbital energy is shared with the gas, and by how the envelope is bound to the star. Population studies usually handle this with a single efficiency parameter whose value is poorly known. Detailed three-dimensional simulations are the best guide, but each one is costly.

The problem asks for a surrogate that predicts the ejected envelope mass and final separation from the properties of the stars, calibrated against three-dimensional simulations. It must be tested on held-out stellar models and must be usable inside a population study.

## Why it matters

Stellar binary modellers need a physically grounded rule for this phase to predict merger rates. The rule also affects predictions for the mass and spin of merged black holes, which gravitational-wave teams compare with detections.

## The benchmark

Status: **needed**.

Reference outcomes come from three-dimensional hydrodynamic simulations of common-envelope phases, some from published studies with openly available data. A set of stellar models is held back by the benchmark keepers, chosen after the surrogate is frozen. The harness reports the ejected-fraction error and the final-separation error on that set, and times evaluation on the stated CPU core.

## What exists today

Analytic prescriptions based on energy balance are used in most population studies. They have one or two free parameters that are tuned to match observations, and they do not capture how the envelope structure matters. Three-dimensional simulations show a wider range of outcomes, but they cover few stellar models and differ between groups in resolution and cooling treatment.

## Where to start

Collect three-dimensional common-envelope results from published studies and check which ones are openly documented. Choose a small set of stellar properties that control the outcome, such as the envelope binding energy and the mass ratio. Fit a surrogate that maps these to the ejected fraction and final separation, and check it on held-back models. Insert the rule into a population synthesis code and report how the merger rates change. Publish the surrogate with its calibration data.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a surrogate that meets the ejected-fraction line for one class of stars, and to a documented change in predicted merger rates when the energy-balance rule is replaced.
