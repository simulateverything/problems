---
id: fast-unfolding-detector-effects
title: Fast unfolding of detector effects in measured spectra
short: Detectors blur what they measure, and this tool undoes that blurring so that a measured spectrum can be compared with theory predictions.
field: particle
tags:
- unfolding
- detector correction
- spectra
- statistics
- measurement
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Published spectra could be unfolded quickly for any model, so theorists could compare their predictions directly with corrected data.
target:
- metric: Bias in the unfolded spectrum against the generator truth, averaged over 10⁴ fresh pseudo-experiments with a known true spectrum
  goal: ≤ 2 % of the statistical uncertainty
- metric: Coverage of the 68 % interval on each bin, measured over the same pseudo-experiments
  goal: between 66 % and 70 %
- metric: Wall time to unfold a 20-bin, two-dimensional spectrum with 10⁶ events, one 64-core CPU node
  goal: ≤ 10 s
compute: A workstation and a set of simulated events with the detector response. An attempt is a few weeks of work and testing.
starting_points:
- name: RooUnfold
  url: https://gitlab.cern.ch/RooUnfold/RooUnfold
  note: A widely used unfolding toolkit that provides the standard methods to compare against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A detector does not record the exact energy or momentum of each particle. Its response blurs and shifts the values, and some events are missed. Unfolding is the step that corrects a measured spectrum for these effects, so that it can be compared with theory. The result is a set of bin contents that describe the true spectrum, with uncertainties that include how the correction was made.

The standard methods are simple to state, but they are sensitive to the choice of regularisation and can bias the result when the bins are fine. Uncertainties also become hard to interpret when the response is poorly known. Theorists often need the unfolded data for many models at once, and each study repeats the same work.

The task is to build an unfolding method that gives unbiased spectra with correct coverage, and that is fast enough to run for many models and many bin choices.

## Why it matters

Measurement groups publish unfolded spectra, and theorists compare their predictions with them. On day one, a group could unfold its own data with the new method and compare the bins with its current result.

## The benchmark

Status: **needed**.

Pseudo-experiments are generated from a known true spectrum and a detector response, with the response generated after the code is frozen. The reference is the generator truth. The harness reports the bias in each bin and the coverage of the 68 % interval over many pseudo-experiments.

Timing is measured on one 64-core CPU node for the 20-bin, two-dimensional case.

## What exists today

Iterative Bayesian and singular value decomposition unfolding are the standard methods, and they are implemented in common toolkits. They work well for moderate bin numbers, but their bias and coverage depend on the regularisation chosen. Methods that keep both under control for fine binning are an active area, and an open tool that meets these checks for a wide range of inputs is not yet common.

## Where to start

Set up a pseudo-experiment generator with a known true spectrum and a realistic response. Measure the bias and coverage of the standard iterative method on it, and find the bin numbers where they fail. Then try a regularisation chosen from the data, and a method that uses a smooth prior, and compare them on the same pseudo-experiments. Check the timing, and test the method on a response generated after the code is frozen.

## What counts

A solution meets the target if its bias is within 2 % of the statistical uncertainty, its coverage is in the stated range, and it meets the timing goal. Partial credit is given for a method that meets the bias and coverage goals for a smaller number of bins, with the results reported.
