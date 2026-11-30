---
id: dynamic-exponent-collapse-tool
title: A tool for the dynamical exponent from imaginary-time data
short: A tool that finds how time and space scale together at a quantum critical point, using imaginary-time simulation data.
field: quantum-matter
tags:
- dynamical exponent
- imaginary time
- scaling collapse
- quantum criticality
- spectral data
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: The dynamical exponent of a new critical point could be measured from simulations that are cheaper than full real-time runs.
target:
- metric: Dynamical exponent recovered from synthetic imaginary-time data with a known scaling form, relative error
  goal: ≤ 2 %
- metric: Dynamical exponent for the 1D transverse-field Ising chain vs the exact value, absolute difference
  goal: ≤ 0.01
- metric: Fit time for a dataset of 30 sizes and 15 temperatures, one 8-core laptop CPU
  goal: ≤ 10 min
compute: Scaling collapses over a grid of sizes and temperatures, using data from imaginary-time simulations that exist already. A laptop is enough for the analysis.
starting_points:
- name: SciPy
  url: https://scipy.org
  note: Standard open tools for the fitting and the collapse.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

At a quantum critical point, time and space scale in a linked way. The dynamical exponent says how many units of space correspond to one unit of time. It controls how fast correlations decay, and it is hard to read from equal-time data alone.

Imaginary-time simulations, which are standard in quantum Monte Carlo, give data that depend on the dynamical exponent. Extracting it means finding a scaling collapse over both size and temperature, and the analytic continuation or noise in the data can blur the answer.

The task is a tool that takes imaginary-time correlation data for a range of sizes and temperatures, finds the dynamical exponent with an error bar, and reports when the data cannot fix it. It should be checked on synthetic data and on the exact Ising chain.

## Why it matters

Physicists who study quantum critical points need the dynamical exponent to identify the universality class. A consistent tool lets them compare results from different simulation codes on a common footing.

## The benchmark

Status: **needed**.

Reference data come from synthetic imaginary-time datasets with known scaling forms, and from the exact imaginary-time correlations of the one-dimensional transverse-field Ising chain. The benchmark uses synthetic parameters fixed after the tool is frozen, and a second set of Ising data kept back for the final check. The harness reports the dynamical exponent error on synthetic and Ising data, and the fit time.

## What exists today

Dynamical exponents are often read from fits to imaginary-time data in individual studies, with custom code. Errors from noise and from the choice of scaling window are frequently underestimated. A standard tool with error analysis is not common.

## Where to start

- Generate imaginary-time correlation data for the Ising chain, where the exact exponent is known.
- Fit the collapse in size and temperature, and find the exponent.
- Add a bootstrap over the data, and report the error bar.
- Test on a second model, and document the cases where the data are too noisy.

## What counts

Meeting the synthetic and Ising targets earns full credit. A tool that recovers the Ising exponent within a few per cent earns partial credit.
