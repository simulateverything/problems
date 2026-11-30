---
id: ml-nuclear-masses-half-lives-unmeasured
title: Learned masses and half-lives for unmeasured neutron-rich nuclei
short: A model that predicts the mass and decay speed of nuclei that have never been made in a lab, which the r-process needs but experiments cannot yet reach.
field: astrophysics
tags:
- nuclear masses
- half-lives
- machine learning
- r-process
- nuclear structure
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Reaction networks for the r-process could use physics-informed inputs for thousands of nuclei that have never been measured, and the predicted uncertainties would show where new experiments are most useful.
target:
- metric: Mean absolute error in mass excess versus measured values for a blind set of nuclei not used in training
  goal: ≤ 0.5 MeV
- metric: Mean absolute error in log10 of beta-decay half-life versus measured values for the same blind set
  goal: ≤ 0.3 dex
- metric: Calibration of predicted 1σ intervals on the blind set, fraction of values inside the interval
  goal: ≥ 60 %
- metric: Prediction time for 10⁵ nuclei, one 64-core CPU node
  goal: ≤ 10 min
compute: Training on the mass and half-life tables takes a few GPU-days. Predictions for the full chart of nuclei run in minutes on a CPU node.
starting_points:
- name: AME (Atomic Mass Evaluation)
  url: https://www-nds.iaea.org/amdc/
  note: The standard evaluated table of measured nuclear masses, used as the training and blind-test source.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The r-process runs through nuclei with many more neutrons than any measured nucleus. Its speed depends on how tightly each nucleus is bound, which sets its mass, and on how fast it decays, which sets its half-life. Neither is measured for most of the nuclei that matter.

Theory models give these values with large errors that grow far from the measured region. A common approach is to fit a physical model to measured masses and then predict the rest. Errors in the predicted masses can change the final pattern substantially.

The problem asks for a model that predicts masses and half-lives for unmeasured nuclei. It must keep honest error bars, and it must do well on nuclei that were not used to train it. Its predictions should follow the known shell structure and should not drift off in regions with no data.

## Why it matters

Nuclear theorists use these predictions to plan experiments at rare-isotope facilities. Nucleosynthesis modellers use them as inputs to r-process networks, so better predictions give more reliable element patterns.

## The benchmark

Status: **needed**.

Reference values are measured masses and half-lives from the evaluated tables. The benchmark keepers choose a blind set of nuclei, drawn from the recent measurements that were added after the model was frozen. Errors are reported on that set alone, along with a calibration check on the predicted intervals. The timing test runs on the stated CPU node.

## What exists today

Physical mass models such as those built on shell-model and macroscopic ideas reproduce measured masses to about a few hundred keV in well-measured regions, but their errors grow far from stability. Machine-learned corrections to these models can improve accuracy in the measured range. Predictions for nuclei far from stability are much less reliable, and their uncertainties are often underestimated.

## Where to start

Start from a physical baseline mass model and learn only its residuals, so the learned part stays small in unmeasured regions. Use features that encode shell closures and pairing. Fit the half-life model to measured values with the same kind of input. Train on everything except a blind set chosen by year of measurement. Test the calibration of the uncertainties and widen them where the model extrapolates. Publish the predicted table and the code that makes it.

## What counts

A solution meets the target if it passes all four lines. Partial credit goes to a mass model that meets the accuracy line on a blind set for one region of the chart, and to a calibrated uncertainty estimate that is correct for the measured region.
