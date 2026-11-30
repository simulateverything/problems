---
id: wiedemann-franz-data-checker
title: A checker for the Wiedemann-Franz law in measured transport data
short: A tool that checks whether measured electrical and thermal conductivity of a metal obey the Wiedemann-Franz law, and flags when they do not.
field: quantum-matter
tags:
- wiedemann-franz
- lorenz number
- transport data
- analysis
- thermal conductivity
difficulty: 15
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could test the law across many published datasets in one step, and spot where the electrons and the heat carriers are no longer the same.
target:
- metric: Lorenz number recovered from synthetic data with known deviations, absolute error
  goal: ≤ 5 % of the Sommerfeld value
- metric: Flagged deviations vs published analyses on 20 public datasets, agreement on the flagged cases
  goal: ≥ 90 % of cases
- metric: Run time for a batch of 50 datasets, one 8-core laptop CPU
  goal: ≤ 2 min
compute: Simple arithmetic and fits over temperature curves, with uncertainty propagation. A laptop is enough.
starting_points:
- name: SciPy
  url: https://scipy.org
  note: Standard open Python tools for fitting and uncertainty estimates.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Wiedemann-Franz law says that in a normal metal, the ratio of thermal to electrical conductivity is set by a fixed number, the Lorenz number, times the temperature. The law works well for many metals, but it can fail in correlated materials, where the heat and the charge may be carried differently.

Testing it means dividing two measured curves, with uncertainties, and comparing the ratio with the Sommerfeld value. The division is easy, but errors in each measurement can mimic a violation, and the analysis is often done inconsistently.

The task is a checker that takes electrical and thermal data from a metal, computes the Lorenz number with proper uncertainties, and says whether the law holds, fails, or cannot be tested with the data given.

## Why it matters

Experimentalists who measure transport in quantum materials use the law as a test of their model. A consistent checker lets them report whether a violation is real or within their errors.

## The benchmark

Status: **needed**.

Reference data come from synthetic datasets with known Lorenz numbers and known noise, and from a set of published datasets with the authors' own conclusions. The benchmark uses synthetic settings fixed after the tool is frozen, and a second set of public datasets held back for the final check. The harness reports the recovered Lorenz number error, the agreement on flagged cases, and the batch run time.

## What exists today

Researchers usually divide the curves by hand, or in simple scripts, and report the ratio without a formal uncertainty. Few shared tools report the distinction between a true violation and a result within the error bars. Consistent treatment across published work is uncommon.

## Where to start

- Write the ratio of thermal to electrical conductivity with error propagation, and test on synthetic data.
- Add a flag that compares the ratio with the Sommerfeld value using the full uncertainty.
- Run the checker on a handful of public datasets, and compare with the published conclusions.
- Document the cases where the data cannot decide.

## What counts

Meeting the recovery and agreement targets earns full credit. A checker that gives correct Lorenz numbers on synthetic data, with uncertainties, earns partial credit.
