---
id: covariance-estimate-fewer-simulations
title: Covariance matrix estimates that need fewer simulations
short: A way to estimate the error matrix of a cosmology measurement from far fewer simulations, while keeping its noise under control.
field: cosmology
tags:
- covariance
- shrinkage
- simulations
- statistics
- cosmology
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Survey analyses could get reliable error matrices from a few hundred simulations instead of many thousands, which cuts the cost of every new data vector.
target:
- metric: Max relative error of the estimated covariance diagonal against a reference covariance from 10⁵ simulations, for a 100-bin data vector, 20 test cosmologies
  goal: ≤ 5%
- metric: Number of simulations needed to reach the accuracy line, for a 100-bin data vector, reported per test case
  goal: ≤ 500
- metric: 'Inverse covariance bias: effect on the Fisher-based parameter widths against the reference covariance, max relative difference, one 64-core CPU node'
  goal: ≤ 3%
compute: CPU cluster time for the reference covariance, which takes many simulations. A few months of work for a strong team.
starting_points:
- name: CCL
  url: https://github.com/LSSTDESC/CCL
  note: Computes the theory power spectra that a covariance model uses as input.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Measuring cosmology from a survey means knowing how the measurements scatter from one sky to another. That scatter is a matrix, the covariance, which is estimated from simulations. A covariance from N simulations is noisy, and the noise grows with the number of bins in the data vector. The inverse of a noisy matrix is biased, and the bias makes the error bars too small.

The standard fix is to run more simulations, which costs a lot. Shrinkage estimators and analytic models reduce the noise but add their own bias, and the choice of shrinkage target is often made by hand.

The problem asks for a covariance estimator that gives accurate error bars from far fewer simulations, with its bias quantified and checked on test cosmologies that were not used to build it.

## Why it matters

Survey analysts would use it on day one to set up a covariance for a new data vector. Fewer simulations means a covariance can be built for each variation of the analysis, not only for the baseline.

## The benchmark

Status: **needed**.

Reference covariances come from 10⁵ simulations for each of 20 test cosmologies, with the cosmologies fixed before freezing. A held-out set of cosmologies and data vectors is chosen by the benchmark keepers after freezing. The harness compares the covariance diagonal, counts the simulations used, and checks the effect on parameter widths in a Fisher forecast. Timing is measured on one 64-core CPU node.

## What exists today

Practitioners use sample covariances with an inverse-bias correction, analytic covariance models, and shrinkage estimators. These work for simple data vectors, but the number of simulations they need grows with the number of bins, and the bias from the shrinkage target is often not measured. A method that gives calibrated error bars with a clear simulation budget is not yet standard.

## Where to start

Start with a sample covariance from a few hundred simulations of a simple two-point data vector. Apply the inverse-bias correction, and compare with the reference covariance. Add a shrinkage towards an analytic model, and tune the shrinkage weight on training cosmologies. Test on held-out cosmologies, and report the parameter-width bias for each.

## What counts

Meets the target if all three lines pass on the held-out set. Partial credit for the diagonal accuracy line met with the Fisher line missed, or for the method working for a fixed data vector length only.
