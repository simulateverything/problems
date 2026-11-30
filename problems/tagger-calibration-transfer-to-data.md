---
id: tagger-calibration-transfer-to-data
title: Moving flavor tagger scale factors from simulation to real data
short: Taggers are trained on simulated jets, and this tool measures how far their performance differs in real collision data, so analyses can correct for it.
field: particle
tags:
- scale factors
- calibration
- flavor tagging
- domain adaptation
- collider
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Each analysis could apply a tagger's efficiency correction from a single, validated method, instead of repeating a long manual calibration for every new tagger.
target:
- metric: Closure of the corrected efficiency on a held-out pseudo-data sample with a known shift, measured as the difference from the true efficiency in each jet momentum bin
  goal: ≤ 2 % absolute
- metric: Agreement with the published calibration of a reference tagger on the same data, as the ratio of the two efficiency corrections in each bin
  goal: within 5 % of 1
- metric: Wall time to produce the full set of corrections, one 64-core CPU node and one H100 GPU
  goal: ≤ 4 h
compute: Access to a large simulated sample and a control sample of real or pseudo-real jets, plus a GPU for the fitting. An attempt is several months of work, mostly on validation.
starting_points:
- name: pyhf
  url: https://github.com/scikit-hep/pyhf
  note: A Python tool for statistical fits of this kind, which a calibration method could use for its likelihood.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A flavor tagger is trained on simulated jets. Real detectors behave a little differently from the simulation, so the efficiency of the tagger in data is not exactly what the simulation predicts. Analyses correct for this with scale factors, which are numbers that rescale the simulated efficiency to match the measured one, bin by bin in jet momentum and other variables.

Measuring these factors takes careful work. Control samples in data have their own backgrounds, and the factors depend on the jet momentum, the pileup and the tagger's working point. Each new tagger has to be calibrated again, and the methods used are often different from one analysis to the next.

The task is to build a method that transfers a tagger's calibration from simulation to data, using control samples, and that gives corrections that agree with the validated calibration of a reference tagger.

## Why it matters

Analysis groups apply these scale factors to every tagged jet in their data. On day one, a group could run the method on its control sample and compare the resulting corrections with the published values for its reference tagger.

## The benchmark

Status: **needed**.

A pseudo-data sample is built from simulation with a known, injected shift in the tagger's efficiency, so the true correction is known. The method is also run on control samples from real collision data, and its output is compared with the published calibration of a reference tagger. The pseudo-data are generated after the code is frozen. The harness reports the closure on pseudo-data and the agreement with the reference corrections.

Timing is measured on one 64-core CPU node and one H100 GPU.

## What exists today

Large experiments calibrate their flavor taggers with control samples and publish the resulting scale factors. These calibrations are checked in detail and are used in published results. The methods are specific to each experiment and tagger, and a general method that transfers a calibration to a new tagger with a documented closure test is not yet standard.

## Where to start

Begin with a pseudo-data sample with a known injected efficiency shift, and check that your correction method recovers the shift. Then add control samples with realistic backgrounds, and measure the correction in bins of jet momentum and pileup. Compare the result with a published calibration of a reference tagger on the same bins. A useful first milestone is closure on the pseudo-data, followed by agreement on real control samples.

## What counts

A solution meets the target if its pseudo-data closure is within 2 % absolute, its agreement with the reference calibration is within 5 %, and it meets the timing goal. Partial credit is given for a method that passes closure on pseudo-data, even if the comparison with the reference calibration is not yet within 5 %.
