---
id: melt-viscosity-surrogate-molecular-weight
title: Viscosity surrogate for polyethylene and nylon melts across molecular weight
short: A fast model that predicts how thick a molten plastic is, from its chain length and temperature, for grades it has not seen.
field: soft-matter
tags:
- viscosity
- surrogate model
- polyethylene
- polyamide
- molecular weight
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Plastic processors could estimate melt flow for new grades before making samples, and narrow down which grades to test.
target:
- metric: Log₁₀ of zero-shear viscosity at processing temperature, against measured literature values for held-out grades of polyethylene and nylon
  goal: ≤ 0.15 decades mean absolute error
- metric: Prediction time for one grade, one 64-core CPU node
  goal: ≤ 1 s
- metric: Viscosity at a molecular weight outside the training range, against measured values
  goal: ≤ 0.3 decades error
- metric: Licence
  goal: OSI-approved, builds from source
compute: Training uses a published rheology data set and one GPU for a few hours. Prediction runs on a laptop CPU.
starting_points:
- name: RDKit
  url: https://github.com/rdkit/rdkit
  note: Converts monomer and repeat-unit structure into features for the model.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Melt viscosity sets how a plastic flows in a machine. It rises steeply with chain length, and it depends on temperature and on how chain lengths are spread out. Processors need the number before they choose a grade, but measuring it for every grade takes time and sample material.

A simple rule of thumb works for one polymer at one temperature. It fails when the chain-length spread changes, or when a new polymer family is tried. Physics models of melt flow need inputs that are hard to know for a new grade.

The task is a surrogate that predicts zero-shear viscosity from chain length, spread and temperature, and works for grades it has not seen. The inputs must be ones a processor can supply, and the model must be checked on held-out grades and out-of-range chain lengths.

## Why it matters

Plastic compounders and mould designers pick melt grades by flow. On day one, a surrogate lets them rank a list of grades before buying samples, and it flags the grades that need a real measurement.

## The benchmark

Status: **needed**.

The reference is a public collection of measured zero-shear viscosities for polyethylene and polyamide melts at several temperatures, drawn from the literature. The held-out part is a set of grades and molecular weights left out of training, with one extra set outside the training range. The harness compares predicted and measured log viscosity and reports the time for one prediction on a laptop CPU.

## What exists today

Empirical viscosity correlations, such as the power-law forms fitted per polymer, are standard and give good results for one family at one temperature. Machine-learned models for polymer properties exist, but few are checked for viscosity across families and molecular weights outside the training range.

## Where to start

Collect a clean data set of measured viscosities for polyethylene and nylon, with the chain-length spread and temperature for each. Fit a baseline power-law correlation first and record its error on held-out grades. Then train a model on the same inputs and compare. Test extrapolation to heavier chains, and report the cases where the model is least certain.

## What counts

A surrogate meets the target if it passes the held-out accuracy, extrapolation and prediction-time lines together. Partial credit goes to a model that passes the held-out accuracy line for polyethylene alone.
