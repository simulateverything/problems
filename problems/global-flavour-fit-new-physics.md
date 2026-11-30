---
id: global-flavour-fit-new-physics
title: A global fit of new-physics flavour couplings to all B and K data
short: Dozens of flavour measurements constrain new particles together, and this tool fits all of them at once to find which new couplings are allowed.
field: particle
tags:
- global fit
- flavour physics
- new physics
- effective couplings
- b decays
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Flavour data could be used as one constraint on every new-physics model, with the correlations between measurements included, rather than as a check on one observable at a time.
target:
- metric: Agreement of the best-fit coefficients and their 68 % intervals with a reference full fit of the same data, on 100 fresh pseudo-data sets, measured as the mean difference in units of the uncertainty
  goal: ≤ 0.1σ
- metric: Agreement of the χ² at the best fit with the reference fit on the same data, measured as the maximum absolute difference over the pseudo-data sets
  goal: ≤ 0.1
- metric: Wall time for a fit with 20 coefficients and the full flavour data set, one 64-core CPU node
  goal: ≤ 6 h
compute: A cluster of CPU nodes, a library of the flavour measurements with their correlations, and a reference global fit code. An attempt is a multi-year effort by a team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Flavour physics has many precise measurements of B and K decays, and each one is sensitive to a different combination of possible new-physics couplings. Global fits combine these measurements to find which regions of the coupling space are still allowed. Several hints of deviations from the Standard Model have appeared in these fits, and whether they are real depends on how the fit is done.

The measurements are correlated, the theory predictions carry uncertainties that are not Gaussian, and the number of coefficients is large. Fits are slow to converge, and each published fit makes its own choices about inputs and nuisance parameters. Comparing results across fits is hard for this reason.

The task is to build an open global flavour fit that includes the correlations and the theory uncertainties, and that reproduces a reference full fit on fresh pseudo-data within the stated agreement.

## Why it matters

Model builders and flavour physicists use global fits to decide which new-physics models survive the flavour data. On day one, a group could enter its model's coefficients and see how well they fit the full data set.

## The benchmark

Status: **needed**.

The reference is a full global flavour fit by an established group, run on the same data. Pseudo-data sets are generated after the code is frozen. The harness compares the best-fit coefficients, their intervals and the χ² with the reference, and times one full fit on one 64-core CPU node.

## What exists today

Global flavour fits are carried out by a few expert groups, and their results are published and used widely. Their codes are partly open, and the choices of inputs and uncertainties differ. An open global fit that a user can rerun, checked against the reference fits on fresh pseudo-data, is not yet widely available.

## Where to start

Collect the measurements and correlations from a published fit, and reproduce the χ² of the reference at the Standard Model point. Fit a small set of coefficients to a subset of observables, and compare with the reference. Extend the coefficient and observable sets step by step, and handle the non-Gaussian theory errors with a fixed treatment. Test the fit on pseudo-data generated after the code is frozen.

## What counts

A solution meets the target if its coefficients agree with the reference within 0.1σ, its χ² agrees within 0.1, and it meets the timing goal. Partial credit is given for a fit with a reduced set of coefficients that meets the agreement goal, with the full set reported.
