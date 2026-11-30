---
id: star-formation-law-stellar-mass-calibration
title: A calibrated star formation law for stellar mass
short: A way to set the star formation rule in a simulation so the galaxies it makes contain as much stellar mass as galaxy surveys have measured.
field: cosmology
tags:
- star-formation
- calibration
- stellar-mass
- subgrid
- galaxies
difficulty: 33
benchmark: needed
status: open
reviewed: false
unlocks: Simulated galaxy populations could be trusted for survey work, because the stars they make would match what the sky shows.
target:
- metric: Stellar mass function between 10⁹ and 10¹¹ solar masses vs public galaxy survey measurements, in a 100 Mpc box on one 64-core CPU node
  goal: ≤ 10% per mass bin
- metric: Cosmic star formation rate density from z = 0 to 2 vs a public observed compilation
  goal: within 0.2 dex
- metric: Wall time for one calibration run of a 100 Mpc box, one 64-core CPU node
  goal: ≤ 2 days
compute: A CPU node for each calibration run. A set of 20 to 50 runs is typical for a search over the rule's settings.
starting_points:
- name: IllustrisTNG
  url: https://www.tng-project.org
  note: A large public simulation project whose galaxy population is a standard point of comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a simulation, stars form from cold dense gas. The simulation cannot resolve the individual clouds, so it uses a rule that turns gas into stars at a set rate. The rule has a few settings, and the stellar mass that comes out depends strongly on them.

Choosing the settings by eye gives a population that looks plausible for one mass range and wrong for others. A fit to many observed mass bins can work, but it can also hide errors that cancel across the bins. The fit must also hold across the redshift range that surveys cover.

The ask: a calibration method for the star formation rule that matches the observed stellar mass function and cosmic star formation rate, with the settings reported and tested on fresh boxes.

## Why it matters

Teams building galaxy models for surveys need the stellar content right. On day one, a group would take a calibrated rule and use it to make a galaxy catalog for testing a lensing or clustering analysis.

## The benchmark

Status: **needed**.

The targets are public measurements of the stellar mass function and the cosmic star formation rate density, taken from published galaxy surveys. Calibration uses one set of boxes, and the final check uses boxes with seeds chosen after the rule is frozen. The harness reports the per-bin error, the star formation rate density error, and the wall time for one run on one 64-core CPU node.

## What exists today

Calibrated star formation rules are used in most large simulations, and their settings are usually tuned by hand against a few observed quantities. The stellar mass function is often matched well at one redshift, and the match at others is weaker. Fitting methods exist, but their results are not always checked on fresh boxes. The degeneracy between settings is not always reported.

## Where to start

Start with a simple star formation rule and build a few boxes with different settings. Measure the stellar mass function and the cosmic star formation rate density at several redshifts, and compare with the public measurements. Fit the settings to the observed bins and check the residuals for patterns. Then run boxes with new seeds and confirm the fit holds. Report which settings are well determined and which trade off against each other.

## What counts

A solution meets the target when the stellar mass, star formation rate and wall time lines are all met. Partial credit goes to a rule that meets the stellar mass line at one redshift, or one that meets the star formation rate line with a larger error in the bins.
