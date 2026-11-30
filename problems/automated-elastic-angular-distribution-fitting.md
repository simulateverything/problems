---
id: automated-elastic-angular-distribution-fitting
title: Automated fitting of elastic scattering angular distributions
short: A tool that fits optical-model parameters to a measured elastic scattering curve, and reports a clean fit with its uncertainty.
field: nuclear
tags:
- elastic-scattering
- optical-model
- fitting
- angular-distribution
- data-analysis
difficulty: 15
benchmark: needed
status: open
reviewed: false
unlocks: Routine analysis of elastic scattering data would take minutes, with consistent fit settings, which lets groups process more of their data.
target:
- metric: Fitted parameters vs. published fits for a set of reference data sets, χ² per point
  goal: Within stated uncertainty for ≥ 90% of parameters
- metric: Wall time for one fit of a standard data set, one laptop CPU
  goal: ≤ 2 min
- metric: 'Test: the tool reproduces the published χ² to three significant figures on the reference sets'
  goal: Pass
compute: A few thousand reaction-model evaluations per fit, on a laptop CPU. Needs a standard reaction code and published reference data.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Elastic scattering angular distributions are measured for many nuclei and energies. Extracting an optical potential from them is a routine but careful task. The fit depends on starting values, on the parameter bounds, and on how the data uncertainties are handled. Groups often do these fits by hand, with settings that are not recorded, so results are hard to repeat. The problem asks for an open tool that takes a measured angular distribution, runs a robust fit with fixed settings, and returns the parameters with uncertainties and a fit report. It should reproduce published fits before being used on new data.

## Why it matters

Experimental groups that measure elastic scattering would use the tool to turn their data into potentials, and to check the fit before publishing. On day one, a user loads a measured distribution, runs the fit, and gets a set of parameters with a report.

## The benchmark

Status: **needed**.

Reference values are published optical-model parameters and χ² values for a set of elastic scattering data sets. The benchmark fixes the reference data sets before the freeze. A held-out set of data sets, chosen by the benchmark keepers after the freeze, is used for the final check. The harness compares the fitted parameters and χ² with the published values and records the run time on one laptop CPU.

## What exists today

Several reaction codes include fitting routines, and many groups have their own scripts. Published fits are usually reported as parameter tables without the settings that produced them. Open tools that give a repeatable fit with a clear report exist for parts of the workflow, but a standard tool is not widely used.

## Where to start

Choose three published elastic data sets with reported parameters. Write a fit that starts from a standard set of values, with fixed bounds and a fixed uncertainty rule. Compare the parameters and χ² with the published values, and fix any differences in settings. Add an uncertainty estimate from the covariance at the minimum, and check it against the published errors. Then write a short report template and test it on a held-out data set.

## What counts

The target is met when at least 90% of fitted parameters agree with the published values within their uncertainties on the reference sets, the χ² matches to three figures, and a fit takes under two minutes. Partial credit goes to a repeatable fit for one data set, with its settings recorded.
