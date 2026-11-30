---
id: calibrated-analytic-continuation-code
title: Analytic continuation from imaginary-time data with calibrated errors
short: A tool that turns noisy imaginary-time data from quantum Monte Carlo into real-frequency spectra, with error bars that have been tested.
field: quantum-matter
tags:
- analytic continuation
- quantum monte carlo
- spectral function
- maximum entropy
- imaginary time
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Quantum Monte Carlo results could be compared with spectra from experiments on the same footing, with honest uncertainty on each peak.
target:
- metric: Spectral peak position and weight vs exact spectrum of a 6-site Hubbard cluster, from noisy synthetic imaginary-time data, relative error
  goal: ≤ 3 %
- metric: Coverage of the stated error bars on 200 synthetic spectra with known answers, fraction inside the bars
  goal: ≥ 90 %
- metric: Wall time for one continuation of 100 imaginary-time points to 500 real frequencies, one 8-core laptop CPU
  goal: ≤ 10 min
compute: Iterative optimisation over a spectrum on a real-frequency grid, with many noise realisations for the error estimate. A laptop is enough.
starting_points:
- name: SciPy
  url: https://scipy.org
  note: Standard open tools for optimisation and linear algebra used in the continuation step.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Quantum Monte Carlo methods compute correlation functions in imaginary time, which is a mathematical shift of the usual time variable. The spectrum that experiments measure lives on the real frequency axis. Turning one into the other, called analytic continuation, is an ill-posed problem: small noise in the imaginary-time data can produce very different spectra.

The standard tool is maximum entropy, which picks the smoothest spectrum that fits the data. It works well, but the error bars it gives are often too small, and different choices of prior change the peaks. Users need to know which features are real.

The task is an open continuation code that returns a spectrum with error bars, and whose error bars are checked by coverage on synthetic data with known answers. It should report when a feature is not resolved, rather than inventing one.

## Why it matters

Researchers who compute spectra with quantum Monte Carlo need real-frequency results to compare with experiments. A tested code with calibrated error bars would make the comparison fair, and would show which peaks the data support.

## The benchmark

Status: **needed**.

Reference data come from synthetic imaginary-time data generated from exact spectra of a 6-site Hubbard cluster, with known noise levels, and from a set of 200 synthetic spectra with known answers. The benchmark uses noise levels and spectra fixed after the code is frozen, plus a held-out set of spectra kept back for the final check. The harness reports the peak errors, the coverage of the error bars, and the run time on one reference laptop.

## What exists today

Maximum entropy and Padé approximants are standard and widely used, and several open codes exist. Their error bars are often underestimated, and the results depend on the prior and on the noise model. Systematic coverage tests are not common in published work.

## Where to start

- Generate noisy imaginary-time data from a known two-peak spectrum, and run a standard maximum entropy fit.
- Compare the peak positions and weights with the truth, and measure the error bar coverage.
- Add a calibration step for the error bars, and repeat the coverage test.
- Test on the cluster spectrum, and report unresolved features.

## What counts

Meeting the peak and coverage targets on the held-out spectra earns full credit. A code with correct peaks on synthetic two-peak spectra, and honest error bars, earns partial credit.
