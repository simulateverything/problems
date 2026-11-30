---
id: galaxy-color-luminosity-calibration-mocks
title: Calibrating galaxy colours and luminosities in mocks to survey statistics
short: A method that adjusts simulated galaxy brightnesses and colours so that the mock matches the counts and colour distributions of a real survey.
field: cosmology
tags:
- galaxy-colours
- luminosity-function
- mock-calibration
- galaxy-surveys
- statistics
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Mocks would reproduce the colour and luminosity statistics that selection depends on, so analyses that cut on colour would be tested against realistic galaxy populations.
target:
- metric: Luminosity function and colour distribution in 5 bands, max relative difference against the survey measurement in matched redshift bins, for 10 redshift slices
  goal: ≤ 5%
- metric: Number counts after a magnitude and colour selection, max relative difference against the survey catalog, for 10 selection cuts
  goal: ≤ 3%
- metric: Wall time to calibrate and assign colours to a mock of 10⁸ galaxies, one 64-core CPU node
  goal: ≤ 2 h
compute: CPU work with a public survey catalog and a set of mock halo catalogs. Several months of work.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A galaxy's brightness in different colour bands depends on its stars, its dust and its age. Survey selections use these brightnesses and colours to decide which galaxies enter a catalog. A mock that gets the masses and clustering right but has the wrong colour distribution will select the wrong galaxies, and its predictions for each cut will be off.

Galaxy formation models predict colours, but their outputs depend on assumptions about dust and star formation that are often tuned by hand. Calibration against the survey luminosity function and colour distribution corrects these, but must be done in each redshift slice, and the galaxies' colours depend on each other through the halo population.

The problem asks for a calibration method that brings a mock's luminosity function, colour distribution and selected number counts into line with a real survey, with a stated tolerance in each redshift slice.

## Why it matters

Survey teams building mocks for selection-dependent analyses would use it on day one. Matching the colour distribution means the mock selects the same galaxies as the survey, which is needed to test analysis choices fairly.

## The benchmark

Status: **needed**.

Reference statistics come from a public survey catalog with luminosity functions and colour distributions in 10 redshift slices, fixed before freezing. A held-out set of selection cuts is chosen by the benchmark keepers after freezing, with cuts not used for calibration. The harness compares the luminosity function, colour distribution and number counts after selection. Timing is measured on one 64-core CPU node for a mock of 10⁸ galaxies.

## What exists today

Semi-analytic and empirical galaxy models are calibrated to survey luminosity functions and colour distributions, and this is standard practice. Calibrations are usually done for one survey and a few selections, and the agreement for other cuts is seldom reported. A general calibration method with a validated tolerance over many selections and redshift slices is not yet standard.

## Where to start

Start with one redshift slice and one survey catalog, and calibrate the luminosity function with a simple parameterized model. Then add the colour distribution as a second constraint. Check the number counts for a few selection cuts that were not used. Extend to all redshift slices, and keep a held-out set of cuts for the final check.

## What counts

Meets the target if all three lines pass on the held-out cuts. Partial credit for the luminosity function and colours matched in a single redshift slice, or for number counts met for one selection type.
