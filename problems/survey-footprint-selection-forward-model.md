---
id: survey-footprint-selection-forward-model
title: Forward model of survey footprints and selection effects for galaxy mocks
short: A way to apply a real survey's footprint, depth and selection to a simulated galaxy catalog, so that the mock looks like what the telescope would see.
field: cosmology
tags:
- selection-function
- survey-footprint
- mocks
- forward-model
- galaxy-surveys
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Teams could compare theory with survey data through the same forward model, instead of correcting the data by hand after the fact.
target:
- metric: Galaxy number density and redshift distribution after selection, max relative difference against the survey's published selection function, for 20 footprint and depth configurations
  goal: ≤ 2%
- metric: Wall time to apply the forward model to one mock catalog of 10⁸ galaxies, one 64-core CPU node
  goal: ≤ 60 s
- metric: Recovery of a known clustering signal after masking and selection, max relative bias in the correlation function, against the input mock, one 64-core CPU node
  goal: ≤ 3%
compute: CPU work with mock catalogs and survey metadata. A few months of work for a strong team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A galaxy survey does not see every galaxy in the sky. Its footprint, depth, and the colour and brightness cuts it makes decide which galaxies enter the catalog. A simulated catalog that ignores these effects will not look like the data, and comparing the two gives wrong conclusions.

Building a forward model means applying the footprint, the depth map and the selection function to each mock. The selection depends on the observed brightness and colour, which depend on the galaxy's properties and the survey conditions. Getting the relation right matters more than getting the mock's total number of galaxies right.

The problem asks for a forward model that applies the survey selection to a simulated catalog, checked against the published selection function, and that preserves a known clustering signal when the mock is masked and selected.

## Why it matters

Survey teams building mock catalogs for analysis, and theorists comparing predictions with data, would use it on day one. The same model gives mocks that match the data for covariance estimates and pipeline tests.

## The benchmark

Status: **needed**.

Reference selection functions come from the published documentation of a survey in a public data release, for 20 footprint and depth configurations chosen before freezing. A held-out set of configurations is chosen by the benchmark keepers after freezing. The harness compares the number density and redshift distribution after selection, and checks that a known input clustering signal is recovered. Timing is measured on one 64-core CPU node for a catalog of 10⁸ galaxies.

## What exists today

Survey collaborations maintain their own forward models for mocks, usually tied to their pipelines and not released in general form. Public tools exist for simple masks and depths. A general forward model that takes any footprint and depth map and a selection function, and that is validated against published selection functions, is not yet a standard tool.

## Where to start

Start with one public survey release and its published depth map and selection cuts. Apply the cuts to a simple mock catalog, and compare the number density and redshift distribution with the published values. Add the footprint and depth maps in a generic format. Check the recovered clustering on a mock with a known signal, and then extend to a second survey.

## What counts

Meets the target if all three lines pass on the held-out configurations. Partial credit for number densities matched for one survey, or for clustering recovery with the selection modelled approximately only.
