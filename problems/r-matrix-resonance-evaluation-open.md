---
id: r-matrix-resonance-evaluation-open
title: Open R-matrix fitting tool for neutron resonances
short: A tool that fits the resonances of a nucleus in the low-energy region, to give the parameters that cross-section libraries need.
field: nuclear
tags:
- r-matrix
- resonances
- neutron-cross-sections
- fitting
- nuclear-data
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Resonance regions, which drive many reactor and shielding results, could be evaluated with a tool that is open, tested, and easy to re-run when new data arrive.
target:
- metric: Fitted total and capture cross sections vs. measured resonance data, one reference nucleus, energies below 1 keV
  goal: χ² per point ≤ 1.5 for the fitted range
- metric: Wall time for a full resonance fit on one nucleus, one 64-core CPU node
  goal: ≤ 6 hours
- metric: 'Test: reproduces the resonance parameters of a published evaluation for three nuclei'
  goal: Within stated uncertainty for ≥ 90% of parameters
compute: Many cross-section calculations for each candidate parameter set, on a CPU node. Needs a measured resonance data set and a published evaluation for comparison.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

At low energies, a neutron interacting with a nucleus excites sharp resonances. The cross sections show many peaks, each with a width and a strength, and these must be fitted to measured data to be used. The R-matrix theory describes resonances in a physically consistent way, and it is standard for the resonance region of nuclear data libraries. Fitting resonances is slow and needs skill, and few open tools handle it end to end. The problem asks for an open R-matrix fitting tool that finds the resonance parameters for one nucleus from measured data, with uncertainties, and reproduces published parameters for other nuclei.

## Why it matters

Evaluators and reactor groups use resonance parameters to predict cross sections in the resonance region, where shielding and self-shielding effects are large. On day one, a user fits the resonances of one nucleus and computes the resulting cross section for a shielding calculation.

## The benchmark

Status: **needed**.

Reference values are measured resonance cross sections for a few nuclei, and published resonance parameters from an established evaluation for three of them. The benchmark fixes the nuclei and the fitting ranges before the freeze. A held-out nucleus, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports the χ² per point, the agreement of the parameters, and the run time on one 64-core CPU node.

## What exists today

R-matrix codes are established and used for resonance evaluations in major libraries. They reproduce measured data well for the nuclei they were built for. Fitting is often done by experts with manual choices of starting values and ranges, and the procedures are not usually open. Resonance uncertainties are a known source of differences between libraries.

## Where to start

Choose one nucleus with a small set of well-measured resonances. Set up an R-matrix model with the standard channels, and fit the resonance energies and widths from starting values taken from the published evaluation. Check the χ² and the cross sections against the data. Add the uncertainty estimate from the covariance at the minimum. Then extend to a second nucleus, and test whether the same fitting rules give the published parameters.

## What counts

The target is met when the fitted cross sections give χ² per point of at most 1.5 over the fitted range, at least 90% of the published parameters are reproduced within their uncertainties, and a fit fits the time limit. Partial credit goes to a correct fit for one nucleus, with the fitting rules documented.
