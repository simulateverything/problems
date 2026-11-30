---
id: form-factor-zexpansion-fit
title: Z-expansion fit for nucleon form factors from lattice and scattering data
short: A joint fit that combines lattice and electron-scattering results for the proton's form factors into one curve with a controlled uncertainty.
field: particle
tags:
- form-factors
- z-expansion
- lattice-qcd
- electron-scattering
- nucleon-structure
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could use one curve for the proton's shape at all momentum transfers, and check how well lattice results agree with the scattering data.
target:
- metric: Recovered charge radius from a synthetic data set with known form factor, relative error
  goal: ≤ 1%
- metric: Coverage of 68% intervals on 500 synthetic data sets with the true truncation of the expansion
  goal: 68% ± 3 points
- metric: Wall time for a joint fit of lattice and scattering data on a laptop CPU
  goal: ≤ 5 min
compute: Fits are cheap. The main cost is collecting and formatting the input data.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The proton's electric and magnetic form factors describe how its charge and magnetization are spread out in space. They are measured by scattering electrons off protons, and they can also be computed on a lattice. The data cover a range of momentum transfer, and the curves must be extended to small and large values to obtain the charge radius and other moments.

The z-expansion writes the form factor as a series in a conformal variable that respects analyticity, which makes the extrapolation controlled. The choice of truncation and the treatment of correlated errors affect the results, and lattice and experimental data sometimes disagree at small momentum transfer.

The ask is a tool that fits the z-expansion to lattice and scattering data together, returns the form factors with error bars that include the truncation, and reports the charge radius.

## Why it matters

The proton radius and the form factors are inputs to atomic physics comparisons and to tests of the proton's structure. A joint fit lets groups compare lattice predictions with the measured curve on one footing.

## The benchmark

Status: **needed**.

Synthetic form factors with known shapes and truncation are generated, with noise matching published data quality. The held-out part is a set of published electron-scattering data sets and public lattice results, added after the tool is frozen. The harness reports the recovered radius on the synthetic sets, the interval coverage over 500 data sets, and the joint fit's agreement with the held-out data. Reference hardware is a laptop CPU.

## What exists today

The z-expansion is widely used in analyses of form factors from both experiments and lattice calculations. Joint fits have been reported, but the input data and truncation choices vary between groups. Public, validated tools for a joint fit with error bars that include truncation are less common than the analyses themselves.

## Where to start

Write a generator for synthetic form factors with a known radius and a z-expansion truncation. Fit the expansion with a fixed truncation rule and check interval coverage. Then fit a published set of electron-scattering data alone, and compare the radius with the published value. Add a public lattice result and check the joint fit's consistency.

## What counts

The tool meets the target if it recovers the radius and passes the coverage test on the synthetic data, and if its joint fit reproduces the published radius from the held-out data. Partial credit goes to a correct fit on the synthetic data, and to a fit to one experimental data set that matches the published result.
