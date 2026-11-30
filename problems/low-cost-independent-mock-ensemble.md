---
id: low-cost-independent-mock-ensemble
title: Thousands of independent survey mocks on a CPU budget
short: A way to make many independent fake sky catalogs of galaxies cheaply, so that the errors of a real survey can be estimated reliably.
field: cosmology
tags:
- mocks
- light-cone
- covariance
- galaxy-surveys
- simulation
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Survey teams could estimate their measurement errors from thousands of realistic mocks, instead of a few dozen expensive ones, which makes the error bars more trustworthy.
target:
- metric: Mean galaxy two-point correlation function and its covariance, against a full N-body reference ensemble, for scales 5 to 200 Mpc/h, max relative difference in the diagonal
  goal: ≤ 5%
- metric: 'Throughput: independent mock light cones per day, one 64-core CPU node'
  goal: ≥ 1000 mocks per day
- metric: 'Covariance accuracy: max relative error of the off-diagonal covariance elements at the survey scales, against a reference ensemble of 10³ full runs, one 64-core CPU node'
  goal: ≤ 10%
compute: CPU cluster time, with a reference set of full simulations. Several months for a strong team.
starting_points:
- name: pyccl
  url: https://github.com/LSSTDESC/CCL
  note: Computes the theory clustering that a mock ensemble has to match.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Survey teams estimate the errors of their measurements by comparing them with many fake sky catalogs, called mocks. Each mock is a realistic simulated universe with galaxies placed as the survey would see them. The spread of results over many mocks gives the covariance, which is needed to turn a measurement into a constraint.

Full N-body simulations give the best mocks, but each one is expensive, and reliable covariance needs thousands of them. Cheap mock methods are fast, but they can get the clustering or the variance wrong on the scales that matter.

The problem asks for a method that makes thousands of independent light-cone mocks on a modest CPU budget, with clustering and covariance that match a full simulation ensemble at the stated level.

## Why it matters

Survey cosmology teams would use it on day one to estimate their error bars. Each survey analysis depends on a covariance matrix, and the mock ensemble sets how precise that matrix can be.

## The benchmark

Status: **needed**.

Reference statistics come from an ensemble of full N-body simulations with light-cone output, with the galaxy assignment fixed before freezing. A held-out set of cosmologies is chosen by the benchmark keepers after freezing. The harness compares the mean correlation function and the covariance at the survey scales. Throughput is measured on one 64-core CPU node, and the reference covariance uses 10³ full runs.

## What exists today

Approximate mock generators, such as lognormal and perturbation-theory-based codes, are used for fast covariance estimates. They are cheap and give good results on large scales, but their clustering and covariance drift away from full simulations on small scales and in the non-Gaussian tails. Full simulation ensembles are accurate but too expensive for thousands of realizations. A method that bridges the two with a checked error is not yet standard.

## Where to start

Start with a fast approximate dark matter light cone, and calibrate its clustering to a small set of full simulations. Add galaxy assignment with a simple halo occupation model. Compare the two-point function and its covariance at the survey scales, and identify where the mocks drift. Add a correction that is fitted to the full runs and tested on held-out cosmologies.

## What counts

Meets the target if all three lines pass on the held-out cosmologies. Partial credit for the mean clustering line met with the covariance line missed, or for throughput met on the largest scales only.
