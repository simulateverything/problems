---
id: galaxy-assignment-clustering-abundance
title: Galaxy assignment that reproduces clustering as well as abundance
short: A way to place galaxies inside dark matter halos so that their numbers and their clustering both match what surveys measure.
field: cosmology
tags:
- galaxy-assignment
- abundance-matching
- clustering
- halo-occupation
- catalogs
difficulty: 44
benchmark: needed
status: open
reviewed: false
unlocks: Mock galaxy catalogs could be made for new cosmologies and survey designs, with the clustering right at the scales that matter.
target:
- metric: Galaxy number density vs a published galaxy survey at the same magnitude or mass cut, measured on one 64-core CPU node
  goal: ≤ 2% difference
- metric: Two-point clustering of galaxies at separations of 1 to 20 Mpc vs the same survey
  goal: ≤ 5% difference
- metric: Time to assign galaxies to a 1024³-particle halo catalog, one 64-core CPU node
  goal: ≤ 10 min
compute: A CPU node for each catalog. The survey comparisons are cheap once the measurements are in hand.
starting_points:
- name: Quijote simulations
  url: https://quijote-simulations.readthedocs.io
  note: Public simulations with halo catalogs, a common test bed for galaxy assignment.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Halo catalogs contain dark matter halos, but surveys see galaxies. To make a mock galaxy catalog, each halo needs a number of galaxies and a placement inside it. Abundance matching ranks halos by mass and assigns galaxies so that the number density matches a survey. This gives the right counts but may get the clustering wrong.

Clustering depends on how galaxies sit inside halos and on their occupation numbers, which abundance matching does not fix. Adding a second rule for the clustering can improve the match, but it adds parameters that can trade against the counts.

The ask: a galaxy assignment rule that matches the survey number density and the clustering at separations from 1 to 20 Mpc, and runs quickly on a large halo catalog.

## Why it matters

Survey teams need mock catalogs to test their analysis and their error bars. On day one, a team would assign galaxies with this rule to a set of halo catalogs and compare the clustering with their survey data.

## The benchmark

Status: **needed**.

Targets come from published survey measurements of galaxy number density and clustering. Test catalogs come from simulations with seeds held out and chosen after the rule is frozen. The harness reports the number density difference, the clustering difference at 1 to 20 Mpc, and the assignment time for a 1024³-particle catalog on one 64-core CPU node.

## What exists today

Abundance matching and halo occupation models are widely used to make galaxy mock catalogs. They reproduce the number density by construction and the clustering with some tuning. Their clustering accuracy is good at large separations and weaker at small ones. Published comparisons are made for a few surveys, and the trade-off between counts and clustering is not always shown.

## Where to start

Build a halo catalog from a validated simulation and assign galaxies by abundance matching. Measure the clustering against a survey measurement, and find the separations where it differs most. Add an occupation rule that depends on halo environment, and tune it so that the clustering improves without changing the number density. Test the result on held-out seeds and time the assignment on one node.

## What counts

A solution meets the target when the number density, clustering and time lines are all met. Partial credit goes to a rule that meets the number density and clustering lines at large separations only, or one that meets both lines for a single survey.
