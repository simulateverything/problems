---
id: ckm-fit-gpu-likelihood
title: A fast GPU likelihood for global fits of the CKM matrix
short: The CKM matrix sets how quarks mix, and this tool fits its parameters to many measurements at once, fast enough to rerun the fit for many inputs.
field: particle
tags:
- ckm matrix
- global fit
- flavour physics
- gpu
- likelihood
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: The CKM fit could be rerun for each new measurement or theory input, so that its consequences for new-physics searches are always current.
target:
- metric: Maximum difference in the global χ² from the reference CKM fit, on 10³ fresh sets of inputs drawn after the code is frozen
  goal: ≤ 0.01
- metric: Wall time for one full fit with all inputs, one H100 GPU
  goal: ≤ 1 s
- metric: Agreement of the fitted values of the four Wolfenstein parameters with the published CKM fit, measured as the difference in units of the uncertainty
  goal: ≤ 0.05σ
compute: A GPU workstation and the list of measured inputs with their correlations. An attempt is a few months of work.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The CKM matrix describes how the quarks mix when they change type. Its entries are not predicted by the Standard Model and must be measured. Global fits combine many measurements, from B and K decays, from meson mixing and from the CP-violating phase, to determine the matrix. Any inconsistency between the fitted values is a potential sign of new physics.

The fit has few free parameters, but many inputs with correlated uncertainties and some non-Gaussian theory errors. Each likelihood evaluation sums contributions from all the inputs. Fast fits would let groups rerun the analysis for each new measurement and each new theory input, and check the consistency of the matrix in real time.

The task is to build a GPU likelihood for the CKM fit that matches the reference fit on fresh sets of inputs and runs a full fit in about a second.

## Why it matters

Flavour physicists use the CKM fit as a starting point for every test of new physics in quark mixing. On day one, a group could update one input and see how the fitted matrix and its consistency change.

## The benchmark

Status: **needed**.

The reference is the published CKM global fit and its list of inputs. Fresh sets of inputs are drawn after the code is frozen, so the code cannot be tuned to them. The harness compares the χ² and the fitted Wolfenstein parameters with the reference, and times one full fit on one NVIDIA H100 GPU.

## What exists today

CKMfitter and UTfit are the long-running global fits of the CKM matrix, and their results are used in many published studies. They are accurate and carefully maintained, and they are run by experts. A fast, open likelihood that a user can rerun for any set of inputs, checked against the reference fits, is not yet widely available.

## Where to start

Collect the inputs and correlations from the reference fit, and build a likelihood that reproduces its χ² at the published values. Check the fitted parameters against the published fit. Then move the sum over inputs onto the GPU, and handle the non-Gaussian theory errors with a fixed grid. Test the code on sets of inputs drawn after it is frozen, and time a full fit.

## What counts

A solution meets the target if its χ² agrees with the reference to 0.01, its fitted parameters agree within 0.05σ, and it meets the timing goal. Partial credit is given for a likelihood that reproduces the reference fit with a slower implementation, with the timing reported.
