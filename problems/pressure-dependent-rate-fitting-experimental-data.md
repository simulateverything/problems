---
id: pressure-dependent-rate-fitting-experimental-data
title: Fitting pressure-dependent rate parameters to experimental data
short: A method that fits the parameters of a pressure-dependent rate expression to measured rate data, so that the fitted curve is reliable across conditions.
field: chemistry
tags:
- rate parameters
- fitting
- pressure dependence
- experimental data
- kinetics
difficulty: 29
benchmark: needed
status: open
reviewed: false
unlocks: Rate expressions for mechanisms could be fitted consistently to measured data, with a stated uncertainty, instead of by hand for each study.
target:
- metric: Mean absolute error in log10 rate constants between the fitted expression and held-out experimental measurements across 0.1 to 10 bar and 500 to 2000 K
  goal: ≤ 0.2 log10 units
- metric: 'Coverage: fraction of held-out experimental points inside the stated 95% uncertainty of the fit'
  goal: ≥ 90%
- metric: Wall time for one fit with up to 200 data points, one 8-core CPU node
  goal: ≤ 10 min
compute: A few CPU-weeks to implement and test the fitting method against published rate data. The fits themselves are quick.
starting_points:
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library with tools for the structures that the fitted barriers depend on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Measured rate constants are often reported at a few pressures and temperatures, and the reported expression is a fit to these points. Different fits can describe the same data equally well and then disagree outside the measured range, which is where a model most needs them. Choosing the form and the parameters carefully matters for the mechanisms that use them.

The problem is to build a fitting method that takes measured rate data and returns a pressure-dependent expression, with parameter uncertainties, that predicts held-out measurements within about 0.2 log10 units across the range. The method must not overfit, and its stated uncertainty must cover most held-out points.

A consistent fitting method would make published rate expressions more comparable and more trustworthy.

## Why it matters

Mechanism builders need one rate expression for each important reaction, and it must hold across the conditions of their model. On day one, a modeller could refit a published rate with its uncertainty and see where the old expression would give misleading predictions.

## The benchmark

Status: **needed**.

The benchmark uses published experimental rate measurements over pressures and temperatures, with the measurements split into a training set and a held-out set chosen once by the benchmark keepers before the method is frozen. The harness reports the held-out errors, the coverage of the stated uncertainties, and the time for one fit on one 8-core node.

## What exists today

Rate expressions are usually fitted by hand or with simple least-squares routines, and their uncertainties are rarely given. Some codes offer automatic fitting, but coverage on held-out experiments is seldom tested. Experimental data are often sparse at the edges of the range.

## Where to start

Collect a set of published rate measurements for one reaction with a range of pressures. Fit a standard pressure-dependent form by least squares and measure the held-out error. Add an uncertainty estimate from the fit covariance or a bootstrap, and measure the coverage. Then test other reactions and check that the fit does not overfit the measured ranges.

## What counts

A submission meets the target if held-out errors are at or below 0.2 log10 units, at least 90% of held-out points fall inside the stated uncertainty, and a fit takes 10 minutes or less on one 8-core node. Partial credit goes to a fit that works for one reaction and to a coverage check on held-out data.
