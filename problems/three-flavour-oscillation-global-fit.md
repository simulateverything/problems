---
id: three-flavour-oscillation-global-fit
title: Fast three-flavour global fit of neutrino oscillation data
short: Many experiments measure neutrino oscillations, and this tool combines their data into one fit of the mixing parameters that runs in minutes.
field: particle
tags:
- neutrino oscillation
- global fit
- mixing parameters
- likelihood
- statistics
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Analysts could test a new idea about neutrino mixing against all the oscillation data within one afternoon, instead of rebuilding each experiment's likelihood.
target:
- metric: Agreement of the best-fit values and 3σ ranges of the six mixing parameters with the published global fit, on the same combined data, measured as the difference in units of the uncertainty
  goal: ≤ 0.1σ
- metric: Agreement of the global χ² with the published fit at the best fit, on 100 fresh pseudo-data sets
  goal: ≤ 0.2
- metric: Wall time for one full fit with all data sets, one 64-core CPU node
  goal: ≤ 10 min
compute: A CPU cluster, the public likelihood inputs of the experiments, and the published global fit results. An attempt is a year or more of work.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Neutrino oscillation data come from solar, atmospheric, reactor and accelerator experiments. Each measures a different combination of the mixing angles, the mass splittings and the CP-violating phase. A global fit combines them into one result, and the fit has to model each experiment's energy range, background and systematic uncertainties.

The global fit is slow to run, because each experiment's likelihood must be computed with the oscillation probabilities at each parameter point. The published fits use their own choices for the inputs and their uncertainties. A new analysis of a model beyond the standard three-flavour case must redo much of this work.

The task is to build an open three-flavour global fit that reproduces the published fit on the same data, and that runs in minutes, so that new ideas can be tested on the full data set.

## Why it matters

Theorists and experimental analysts use global fits to test new ideas about neutrino mixing. On day one, a group could compare a new model's predictions with the full data set and see the change in the fit.

## The benchmark

Status: **needed**.

The reference is the published three-flavour global fit on the same combined data. Pseudo-data sets are generated after the code is frozen and used for the χ² comparison. The harness reports the best-fit parameters, their ranges and the χ² against the reference, and times one full fit on one 64-core CPU node.

## What exists today

Published global fits of neutrino oscillation data are carried out by a few groups and are used widely. Their likelihoods are partly open, and the treatment of systematic uncertainties differs between them. An open, rerunnable global fit that reproduces the published results on the same data is not yet widely available.

## Where to start

Collect the public likelihoods of two or three experiments, and reproduce the published χ² at the best fit. Add the other experiments one at a time, checking each against the published result. Use the flavour-evolution code for the probabilities, and cache the parts that do not depend on the parameters. Test the fit on pseudo-data generated after the code is frozen, and time one full fit.

## What counts

A solution meets the target if its best-fit values agree with the published fit within 0.1σ, its χ² agrees within 0.2, and it meets the timing goal. Partial credit is given for a fit of a subset of experiments that reproduces the published results, with the full combination reported.
