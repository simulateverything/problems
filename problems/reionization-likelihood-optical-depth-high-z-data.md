---
id: reionization-likelihood-optical-depth-high-z-data
title: Reionization history likelihood from high-redshift observations
short: A way to combine measurements of the early universe's ionization state from quasars, galaxies and the CMB into one consistent constraint on reionization.
field: cosmology
tags:
- reionization
- likelihood
- optical-depth
- high-redshift
- inference
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: The reionization history could be constrained from all the data at once, instead of separate probes that may disagree, which would make 21-cm predictions more reliable.
target:
- metric: Posterior on the reionization midpoint and duration from the combined likelihood, against a reference from an independent analysis on 100 mock datasets, max relative difference in the midpoint
  goal: ≤ 5%
- metric: Coverage of the 68% credible region on 200 mock datasets with known reionization histories, fraction inside the region
  goal: ≥ 66%
- metric: Wall time for one likelihood evaluation with all data sets, one laptop CPU core
  goal: ≤ 0.5 s
compute: CPU work with a set of public high-redshift data and a reionization model. Several months of work for a strong team.
starting_points:
- name: emcee
  url: https://github.com/dfm/emcee
  note: A simple sampler to test the likelihood on mock data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Reionization left traces in several places: the CMB has a polarization signal from free electrons after reionization, quasar spectra show the gas that was still partly neutral, and galaxies at high redshift show how fast the universe became ionized. These probes are not independent, and each depends on a model of the sources and the gas.

Combining them is hard. Each probe has its own systematics, and a joint likelihood must treat the reionization model consistently across all of them. Probes that disagree point to a flaw in the model or in the data, and it is not always clear which.

The problem asks for a joint likelihood for the reionization history that uses the CMB, quasar and galaxy data, with a model that is consistent across the probes, and with a coverage test on mock datasets showing that the credible regions are reliable.

## Why it matters

Reionization theorists and survey teams would use it on day one. They can test whether the probes agree, and feed a consistent reionization history into their 21-cm predictions.

## The benchmark

Status: **needed**.

The reference is an independent analysis of 100 mock datasets, with reionization histories fixed before freezing. A held-out set of 200 mock datasets with known histories is drawn by the benchmark keepers after freezing, with a model family not used in tuning. The harness compares the posterior midpoint and duration, and counts the coverage of the 68% region. Timing is measured on one laptop CPU core for one likelihood evaluation.

## What exists today

Reionization constraints from the CMB, quasars and galaxies are combined in some analyses, usually with simple parametrized histories. These analyses report the agreement between probes, but coverage on mock datasets is seldom tested. A joint likelihood with a consistent model and a validated coverage is not yet standard.

## Where to start

Start with a simple parametrized reionization history, and build the likelihood for the CMB optical depth alone. Add the quasar neutral-fraction constraints, and check coverage on mocks. Then add the galaxy data, and check whether the combined posterior remains reliable. Use the mocks to find where the probes disagree.

## What counts

Meets the target if all three lines pass on the held-out mocks. Partial credit for the CMB and quasar probes combined with coverage met, or for the midpoint line met on one probe pair only.
