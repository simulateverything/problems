---
id: lepton-universality-ratio-predictor
title: Predictions for lepton universality ratios with QED corrections
short: The rates of decays into electrons and into muons should be equal, and this tool predicts the small expected difference, including the electromagnetic corrections.
field: particle
tags:
- lepton universality
- qed corrections
- b decays
- flavour physics
- ratio
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Tests of lepton universality could be compared with a prediction that includes the electromagnetic effects consistently, which removes a large source of disagreement between published values.
target:
- metric: Agreement of the predicted ratio of muon to electron decay rates with the published reference prediction for the reference inputs, measured as the relative difference
  goal: ≤ 0.5 %
- metric: Agreement of the QED correction with a reference numerical calculation on 10³ fresh kinematic points, measured as the maximum relative difference
  goal: ≤ 0.1 %
- metric: Wall time for one ratio with full QED correction, one 64-core CPU node
  goal: ≤ 10 s
compute: A workstation and a reference numerical code for the QED correction. An attempt is a few months of work.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Standard Model treats electrons, muons and taus in the same way, except for their masses. This is called lepton universality, and tests of it are a sensitive way to find new particles that couple to only some leptons. Ratios of decay rates into different leptons are measured because many uncertainties cancel in them.

The ratios are very close to one, and the small deviation from one has to be predicted precisely. The leading electromagnetic corrections depend on the kinematics of the decay and on the charge of the particles. They are computed numerically, and the results differ between published treatments, which makes comparisons harder.

The task is to build a tool that predicts these ratios with the electromagnetic correction computed consistently, and that agrees with a reference numerical calculation over fresh kinematic points.

## Why it matters

Flavour physicists use lepton universality ratios to test new physics in B decays. On day one, a group could compare the predicted ratios with its measurements, with the correction included.

## The benchmark

Status: **needed**.

The reference is a numerical calculation of the QED correction, run on fresh kinematic points drawn after the tool is frozen, and the published prediction for the reference inputs. The harness reports the ratio and the largest relative difference in the correction on the kinematic points.

Timing is measured on one 64-core CPU node for one ratio with full correction.

## What exists today

Published predictions of lepton universality ratios include electromagnetic corrections, and open packages implement them. The numerical treatment of the correction varies between calculations, and the differences matter at the level of current measurements. A single consistent tool checked against a reference numerical calculation on fresh points is not yet standard.

## Where to start

Reproduce the published ratio for the reference inputs, and identify the parts of the correction that depend on kinematics. Build a reference numerical calculation for a few kinematic points, and compare it with the tool. Then fit the kinematic dependence with a smooth approximation, check the approximation on fresh points, and time one ratio.

## What counts

A solution meets the target if its ratio agrees with the published value within 0.5 %, its correction agrees with the reference within 0.1 %, and it meets the timing goal. Partial credit is given for a tool that reproduces the published ratio, with the correction check reported.
