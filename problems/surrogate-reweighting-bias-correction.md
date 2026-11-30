---
id: surrogate-reweighting-bias-correction
title: Reweighting method to correct surrogate event samples without bias
short: A way to make a surrogate's events exact on average, by reweighting them with a learned ratio that corrects their distributions.
field: particle
tags:
- reweighting
- surrogate-models
- bias-correction
- simulation
- generative-models
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Surrogate samples could be used in measurements that need unbiased distributions, with the residual error set by the weights rather than by the surrogate.
target:
- metric: Bias of the corrected distribution averages, such as mean and width, against the full simulation on 10⁶ held-out events, relative difference
  goal: ≤ 0.5%
- metric: Effective sample size after reweighting, as a fraction of the number of surrogate events
  goal: ≥ 50%
- metric: Wall time to compute the weights for 10⁶ events, one H100 GPU
  goal: ≤ 2 min
compute: Training a classifier to estimate the weights on full-simulation and surrogate samples. Most cost is in the full-simulation sample.
starting_points:
- name: Pythia
  url: https://pythia.org
  note: Generator that can provide full-simulation reference samples for the weight training.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A surrogate model may get some distributions slightly wrong, and the error is hard to remove by retraining alone. Reweighting gives each surrogate event a weight equal to the ratio of the true to the surrogate density, so that averages become exact in the limit of perfect weights. The weights are estimated with a classifier, often from a small full-simulation sample, which gives an unbiased correction with a statistical error.

The method works only when the weights are well behaved. Large weights reduce the effective sample size and increase the variance, and a poor classifier can add bias. The effective sample size is therefore a key figure, and it trades off against the size of the correction.

The ask is a reweighting method that makes the averages of a surrogate sample agree with full simulation within the stated bias, while keeping a large enough effective sample size.

## Why it matters

Measurements that depend on fine distributions, such as the shape of a jet mass spectrum, need unbiased simulations. Reweighting lets a surrogate be used in such analyses with a stated residual bias.

## The benchmark

Status: **needed**.

The reference is full simulation of a standard process at the same settings, with a held-out sample of 10⁶ events. The surrogate is trained on a separate sample, and the weights are fitted on a training sample of full simulation. The harness compares the corrected averages with the held-out full simulation, and reports the effective sample size. Reference hardware is one H100 GPU for the weight calculation.

## What exists today

Classifier-based reweighting is standard in particle physics for correcting simulations and for transferring samples between conditions. Its use with surrogate generators is more recent, and studies show that bias can be reduced substantially. The trade-off between bias and effective sample size depends on the classifier and on the size of the full-simulation sample.

## Where to start

Train a surrogate on a simple distribution with a known small mismodelling, and fit the reweighting classifier on a small full-simulation sample. Check the bias of the mean on a held-out sample, and measure the effective sample size. Vary the size of the full-simulation sample, and find the point where the effective sample size falls below the target.

## What counts

The method meets the target when the held-out averages are unbiased within the stated limit, with the effective sample size and weight time met. Partial credit goes to a bias correction for a single distribution, and to a measured trade-off between bias and effective sample size.
