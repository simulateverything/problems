---
id: photometric-redshift-scatter-forward-model
title: Photometric redshift error forward model for galaxy mocks
short: A way to add realistic redshift errors to a simulated galaxy catalog, so that analyses based on photometric redshifts can be tested fairly.
field: cosmology
tags:
- photometric-redshift
- redshift-errors
- forward-model
- mocks
- galaxy-surveys
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Photometric surveys could test their redshift-binned analyses on mocks that include the same redshift errors, so biases show up before the data arrive.
target:
- metric: Scatter and outlier fraction of the photometric redshifts in the mock, against a reference photometric-redshift code applied to matched simulated photometry, 20 survey configurations
  goal: ≤ 2% absolute difference in outlier fraction
- metric: Clustering bias after photometric-redshift binning, max relative difference in the angular correlation function against a full photometry reference, one 64-core CPU node
  goal: ≤ 3%
- metric: Wall time for 10⁸ galaxies, one 64-core CPU node
  goal: ≤ 30 min
compute: CPU work with simulated photometry and a reference photometric-redshift code. Several months of work for a strong team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most large photometric surveys do not measure exact distances to galaxies. They estimate redshifts from brightness in a few colour bands, and those estimates have scatter and a fraction of gross outliers. Binning galaxies by estimated redshift smears the true clustering and can bias the answer, and the size of this bias depends on the error model.

Testing an analysis for these effects needs mock catalogs with the same kind of errors. A fast error model that reproduces the scatter and outliers of a full photometric code is needed, since running the full code on every mock is too costly.

The problem asks for a forward model that adds photometric redshift errors to a mock catalog, reproduces the scatter and outliers of a full code, and leaves the clustering bias after binning within a stated tolerance.

## Why it matters

Photometric survey teams would use it on day one to test their redshift-binned clustering and lensing analyses for bias. They can then decide how much redshift error the analysis can tolerate.

## The benchmark

Status: **needed**.

Reference redshifts come from a standard photometric-redshift code applied to simulated photometry for 20 survey configurations, fixed before freezing. A held-out set of configurations is chosen by the benchmark keepers after freezing. The harness compares the scatter and outlier fraction, and the clustering after binning against a reference with full photometry. Timing is measured on one 64-core CPU node for 10⁸ galaxies.

## What exists today

Photometric-redshift codes, both template-based and machine-learned, are standard in survey pipelines. Applying them to simulated photometry is costly, so mock studies often use a Gaussian error with a fixed outlier rate. That simple model misses colour-dependent errors and can understate the binning bias. A fast model that reproduces a full code's error structure is not yet standard.

## Where to start

Start with a single survey configuration and a standard photometric-redshift code applied to simulated photometry, to get a reference scatter and outlier fraction. Build a fast error model that depends on the true redshift and the galaxy colours. Fit it to the reference, then test the clustering bias after binning. Extend to other configurations and check on the held-out set.

## What counts

Meets the target if all three lines pass on the held-out configurations. Partial credit for scatter and outliers matched in one configuration, or for a fixed-scatter model that meets the binning bias line only.
