---
id: cluster-catalog-selection-mock-model
title: Mock galaxy cluster catalogs with observational selection
short: A way to build fake catalogs of galaxy clusters as an X-ray or microwave telescope would find them, including the mass-observable relation and its scatter.
field: cosmology
tags:
- galaxy-clusters
- selection-function
- mass-observable
- mocks
- x-ray
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Cluster-count cosmology could be tested with mocks that include the selection and scatter of real surveys, which matter for the interpretation of cluster counts.
target:
- metric: Cluster counts in mass and redshift bins after selection, max relative difference against a full hydrodynamical reference with observable modelling, 10 survey configurations
  goal: ≤ 5%
- metric: Scatter of the mass-observable relation, absolute difference from the reference in the log-mass dispersion, 10 survey configurations
  goal: ≤ 0.02 dex
- metric: Wall time for one full cluster catalog from a halo catalog of 10⁷ halos, one 64-core CPU node
  goal: ≤ 10 min
compute: CPU work with hydrodynamical reference catalogs and survey response functions. Several months of work for a strong team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Galaxy clusters are the largest bound objects in the universe. Their number as a function of mass and redshift is a sensitive test of cosmology. A survey does not see the true mass of a cluster, though. It measures an observable, such as X-ray brightness or the Sunyaev-Zeldovich signal, that scatters around the mass, and it only sees clusters above a detection threshold.

A fair comparison with theory needs mock catalogs that include the observable, its scatter, and the selection. Those effects depend on the survey's sensitivity, its footprint and the cluster's sky position. Full hydrodynamical reference catalogs are expensive, so the mock must rely on a fast model fitted to them.

The problem asks for a mock generator that applies the observable, its scatter and the survey selection to a halo catalog, reproducing the counts and scatter of a hydrodynamical reference for a range of survey designs.

## Why it matters

Cluster cosmology teams would use it on day one to predict the counts a survey should see for a given model. The scatter and selection must be modelled correctly, or the cosmology inferred from the counts is biased.

## The benchmark

Status: **needed**.

Reference catalogs come from hydrodynamical simulations with observable modelling, for 10 survey configurations fixed before freezing. A held-out set of configurations is chosen by the benchmark keepers after freezing, with selection thresholds outside the training set. The harness compares the counts in mass and redshift bins and the scatter of the mass-observable relation. Timing is measured on one 64-core CPU node for a halo catalog of 10⁷ halos.

## What exists today

Survey collaborations build cluster mocks from their own observable models and selection functions, usually tied to their data and not released in general form. Hydrodynamical simulations give realistic observables, but for a limited volume. Simple scatter models are used widely and are fitted to data. A general mock generator with a validated error over many survey designs is not yet standard.

## Where to start

Start with one survey configuration, and fit a simple mass-observable relation with a log-normal scatter to the hydrodynamical reference. Apply a detection threshold and compare the counts. Add the dependence of the scatter on mass and redshift, then the survey footprint. Test on the held-out configurations, and widen the error where the scatter is poorly constrained.

## What counts

Meets the target if all three lines pass on the held-out configurations. Partial credit for the counts matched for one survey design, or for the scatter matched with the counts approximate.
