---
id: smeft-global-fit-rg-running
title: A fast global fit of SMEFT coefficients with renormalisation-group running
short: This tool fits the strengths of many possible new interactions to precision data, taking into account how each one changes with energy.
field: particle
tags:
- smeft
- effective field theory
- global fit
- precision
- renormalisation group
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Precision data could constrain many new interactions at once, with the energy dependence included, so that a new model can be checked against the full set of constraints in one step.
target:
- metric: Agreement of the best-fit coefficients and their 68 % intervals with a reference full fit of the same data, on 100 fresh pseudo-data sets, measured as the mean difference in units of the uncertainty
  goal: ≤ 0.1σ
- metric: Accuracy of the running from the matching scale to the measurement scale, against a numerical solution of the renormalisation-group equations, for each coefficient
  goal: ≤ 1 % relative
- metric: Wall time for a fit with 40 Wilson coefficients and the full precision data set, one 64-core CPU node
  goal: ≤ 1 h
compute: A cluster of CPU nodes, a library of precision measurements with their correlations, and the reference fitting code. An attempt is a year or more of work by a small team.
starting_points:
- name: Wilson
  url: https://github.com/wilson-eft/wilson
  note: A Python package for running and matching effective field theory coefficients, which supplies the running for the fit.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Standard Model is very well tested, but new particles that are too heavy to produce directly could still leave small traces in precision measurements. Effective field theory describes these traces with a set of coefficients for interactions of the Standard Model particles, called SMEFT coefficients. Measurements at the Z pole, in the Higgs sector and in flavour physics each constrain different combinations of these coefficients.

The coefficients change with energy, so a result measured at one scale must be run to a common scale before the fit. The equations for this running couple many coefficients together. The fit itself has dozens of parameters, correlated measurements and nuisance terms, and a full fit can take a long time to converge, which discourages repeated tests.

The task is to build a fast global SMEFT fit that includes the running, and that matches a reference full fit on fresh pseudo-data.

## Why it matters

Theorists who study new physics use SMEFT fits to test models against precision data. On day one, a group could enter a new model's matching conditions and see which coefficients it constrains, with the running included.

## The benchmark

Status: **needed**.

The reference is a full SMEFT fit by an established global fitting framework, run on the same pseudo-data. The pseudo-data sets are generated after the code is frozen. The harness compares the best-fit coefficients and their intervals with the reference, and checks the running against a numerical solution of the renormalisation-group equations.

Timing is measured on one 64-core CPU node for a fit with 40 coefficients.

## What exists today

Public SMEFT fitting tools include global frameworks and running codes, and they are used in published analyses. Their full fits can be slow, and the running for many coefficients is computed with separate tools. A single fast fit that includes running for all coefficients, and that is checked against a reference fit on fresh data, is not yet widely available.

## Where to start

Begin with the running for a small set of coefficients, and compare it with a numerical solution of the equations. Then build a fit with a few coefficients and a small set of precision observables, and compare it with the reference fit on pseudo-data. Extend the coefficient set and the observables, and track the timing. Check the results on pseudo-data generated after the code is frozen.

## What counts

A solution meets the target if its fit agrees with the reference to within 0.1σ, its running is within 1 %, and it meets the timing goal. Partial credit is given for a fit with a reduced set of coefficients that meets the agreement goal, with the full set reported.
