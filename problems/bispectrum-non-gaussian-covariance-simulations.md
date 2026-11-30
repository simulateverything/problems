---
id: bispectrum-non-gaussian-covariance-simulations
title: Non-Gaussian covariance estimates for the galaxy bispectrum
short: A method that estimates the error matrix of the three-point clustering of galaxies, which is much larger than its Gaussian approximation, from a modest set of simulations.
field: cosmology
tags:
- bispectrum
- covariance
- non-gaussian
- three-point
- galaxy-surveys
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Analyses that use the bispectrum, which carries information the power spectrum misses, could be run with trustworthy error bars.
target:
- metric: Max relative error of the bispectrum covariance diagonal against a reference from 10⁴ simulations, for triangles with k up to 0.3 h/Mpc, 20 test cosmologies, computed on one 64-core CPU node
  goal: ≤ 10%
- metric: Number of simulations needed to reach the accuracy line, reported per test case
  goal: ≤ 1000
- metric: Wall time to build the covariance for one survey geometry, one 64-core CPU node
  goal: ≤ 12 h
compute: CPU cluster time for simulations, plus a reference covariance from a large set of runs. A year for a strong team.
starting_points:
- name: CCL
  url: https://github.com/LSSTDESC/CCL
  note: Provides the Gaussian and power-spectrum theory that a non-Gaussian model builds on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The bispectrum is the three-point function of galaxy clustering. It counts how often three galaxies are found at configurations that form triangles of given size, and it carries information on the bias and on the non-Gaussian growth of structure that the power spectrum does not contain.

Its covariance is much harder than the power-spectrum covariance. The Gaussian approximation misses terms that come from the mode coupling of the large-scale structure, and these terms can dominate for triangles at high wavenumber. Estimating them needs many simulations, each with a survey geometry.

The problem asks for a method that gives an accurate bispectrum covariance from a modest number of simulations, validated on test cosmologies and with a clear simulation budget.

## Why it matters

Survey teams that want to use the bispectrum in their analysis would use it on day one. Without a trustworthy covariance, the extra information cannot be used, and the error bars cannot be checked.

## The benchmark

Status: **needed**.

Reference covariances come from 10⁴ N-body simulations for each of 20 test cosmologies, with the set fixed before freezing. A held-out set of cosmologies and survey geometries is chosen by the benchmark keepers after freezing. The harness compares the diagonal of the bispectrum covariance, counts the simulations used, and times the build for one survey geometry on one 64-core CPU node.

## What exists today

Mock-based covariance estimates from many simulations are the standard, and analytic approximations exist for the leading non-Gaussian terms. The analytic models miss parts of the mode coupling at high wavenumber, and the simulation estimates need large sets of runs. Methods that combine the two with a checked error are at research stage, and a validated, general method is not yet standard.

## Where to start

Start with the Gaussian bispectrum covariance and measure the difference from a reference at a few triangle configurations. Add the leading non-Gaussian analytic terms, and measure again. Then fit a correction to a modest set of simulations, using the analytic model as a base. Test on held-out cosmologies and report the number of simulations used at each step.

## What counts

Meets the target if all three lines pass on the held-out set. Partial credit for the covariance accurate at large scales only, or for the analytic-plus-correction method accurate for a single cosmology.
