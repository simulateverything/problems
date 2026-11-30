---
id: whole-brain-model-fitted-to-brain-scans
title: Whole-brain models that fit brain scans in under an hour
short: A way to run a model of the whole human brain, with many regions coupled together, fast enough to fit it to brain scans for many individuals.
field: neuroscience
tags:
- whole-brain model
- fmri
- connectome
- parameter fitting
- multiscale
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Clinicians and researchers could fit a personal brain model to a patient's scan, and test how a planned intervention might change activity.
target:
- metric: Correlation between simulated and measured functional connectivity from fMRI, held-out individuals, using the reference parcellation
  goal: ≥ 0.6 Pearson r
- metric: Test-retest reliability of fitted parameters across two scans of the same person, intraclass correlation
  goal: ≥ 0.7
- metric: Wall time for one full fit, about 500 simulated trials of 1 hour of brain activity each, one H100 GPU
  goal: ≤ 1 h
- metric: Speed-up over The Virtual Brain on one 64-core CPU node, for the same model and parcellation
  goal: ≥ 50×
compute: A full fit for one person takes about an hour on one GPU. Developing and testing the method takes a few GPU-months across the benchmark cohort.
starting_points:
- name: The Virtual Brain
  url: https://github.com/the-virtual-brain/tvb-root
  note: The established framework for whole-brain models, and the reference for speed and output.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Brain scans show which regions tend to be active together over several minutes. Whole-brain models try to reproduce this pattern by simulating many regions, connected by a network taken from brain scans, with each region running a simplified model of neural activity.

Fitting such a model to one person is slow. Each guess needs a long simulation, and many guesses are needed before the fit settles. As a result, most studies fit a few parameters at group level and rarely check whether an individual fit is repeatable.

The problem is to build a simulator and fitting method that runs a whole-brain model fast enough to fit many individuals, and that gives parameters which stay the same when the scan is repeated.

## Why it matters

Groups studying epilepsy, depression and ageing use whole-brain models to ask how brain activity changes. On day one a group would fit the model to a cohort of scans in one overnight run instead of over several weeks.

## The benchmark

Status: **needed**.

The reference is a public set of resting-state fMRI scans that includes repeat scans of the same people, with a standard brain parcellation and structural connectome, such as the Human Connectome Project data. The held-out part is individuals and scans not used for choosing settings, and the repeat scans are used to score reliability. The harness reports the connectivity fit, reliability and wall time on one H100, and speed against The Virtual Brain on one 64-core CPU node.

## What exists today

The Virtual Brain and related frameworks run whole-brain models on CPUs and GPUs, and they are used in many published studies. Individual fitting usually relies on slow search over a few parameters, and fits are not always checked for reliability across scans. Group-level results are widely reported. Reliable individual fits at this speed are not yet standard.

## Where to start

Begin with a small parcellation and a neural mass model, and check your simulator against The Virtual Brain output for one region. Batch many parameter guesses on the GPU so that they fit in parallel. Use simulation-based inference to estimate parameter spreads. Measure test-retest reliability early, because a fit that looks good but changes between scans is not useful. Scale to the full parcellation only after that.

## What counts

Meets the target if the connectivity, reliability and fit-time lines pass on held-out individuals and the speed line is met. Partial results earn credit for the speed line alone, or for reliable fits on a smaller parcellation.
