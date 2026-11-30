---
id: reaction-cross-section-emulator-unstable-beams
title: Emulator for reaction cross sections of unstable beams
short: A fast model that predicts how likely a rare nucleus is to react with a target, for many isotopes at once.
field: nuclear
tags:
- reaction-cross-section
- emulator
- radioactive-beams
- machine-learning
- surrogate-model
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Planning of rare-isotope experiments and of reaction-based studies could check many isotopes at once, rather than one at a time.
target:
- metric: Predicted total reaction cross section vs. measured values, held-out projectile-target pairs at energies above 100 MeV per nucleon
  goal: ≤ 10% mean absolute relative error
- metric: Time for 10⁵ predictions after training, one laptop CPU
  goal: ≤ 1 min
- metric: Fraction of held-out predictions where the stated interval covers the measured value
  goal: ≥ 90%
compute: Training on a set of published cross sections and a few reaction-model runs. Evaluation runs on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Total reaction cross sections tell us how likely a projectile is to react with a target, and they are needed for many experiments with rare isotopes. Measurements exist only for a small set of projectile-target pairs, and full reaction calculations are costly to repeat for each one. Simple geometric formulas work for stable nuclei but can miss the effect of loosely bound nucleons. The problem asks for a fast emulator that predicts these cross sections over a wide range of isotopes and targets, with an interval for each prediction that is checked on held-out data. It should say clearly where it is outside its range.

## Why it matters

Experimentalists planning rare-isotope runs would use it to estimate rates and transmissions before the beam time. On day one, a user enters a list of isotopes and a target, and gets predicted cross sections with intervals.

## The benchmark

Status: **needed**.

Reference values are measured total reaction cross sections for projectile-target pairs above 100 MeV per nucleon, from published data. The benchmark fixes the training pairs before the freeze, and a held-out set of pairs, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports the mean relative error, the interval coverage, and the evaluation time on a laptop CPU.

## What exists today

Geometric and semi-empirical formulas for reaction cross sections are widely used and work well for stable nuclei. Reaction models with the full structure give better results for weakly bound isotopes, at higher cost. Machine-learning fits to measured cross sections have been published, but many are tied to specific data sets. Open emulators with a tested interval for unmeasured pairs are not common.

## Where to start

Gather published reaction cross sections for a set of projectile-target pairs, and fit a simple semi-empirical formula as a baseline. Train a small emulator on the same data, with the baseline as an input, and test it on held-out pairs. Add an interval from an ensemble or a Gaussian process, and check the coverage. Compare the extrapolation to a few isotopes far from the training set, and state where the emulator should not be used.

## What counts

The target is met when the mean relative error on held-out pairs is within 10%, the intervals cover at least 90% of measured values, and evaluation is quick. Partial credit goes to a baseline formula that is checked against data, or to an emulator that meets the accuracy goal for stable projectiles only.
