---
id: rare-kaon-decay-sm-prediction
title: Standard Model predictions for rare kaon decays with full uncertainties
short: Kaons very rarely decay into a pair of neutrinos and a pion, and this tool predicts how often that happens, with the uncertainties that come from the quark physics.
field: particle
tags:
- kaon decays
- rare decays
- flavour physics
- uncertainty
- standard model
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Searches for new physics in rare kaon decays could compare their measurements with a prediction that has its uncertainties propagated, not only a central value.
target:
- metric: Agreement of the central branching ratio with the published Standard Model prediction for the reference inputs, measured as the relative difference
  goal: ≤ 1 %
- metric: Coverage of the stated 68 % uncertainty band, measured on 10⁴ fresh input sets against a reference Monte Carlo propagation of the same inputs
  goal: ≥ 66 % and ≤ 70 %
- metric: Wall time for one prediction with full uncertainty propagation, one 64-core CPU node
  goal: ≤ 1 s
compute: A workstation and the published inputs with their uncertainties. An attempt is a few months of work.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The decay of a charged kaon into a charged pion and a neutrino-antineutrino pair is one of the rarest processes studied in flavour physics. The Standard Model predicts its rate very precisely, because the dominant contribution is a loop of heavy quarks with little hadronic uncertainty. Any sizeable deviation would point to new particles that contribute to the loop.

The prediction depends on the quark mixing parameters, on the masses of the heavy quarks, and on small hadronic corrections. Each input carries an uncertainty, and the uncertainty band of the prediction must be propagated correctly. Some inputs are correlated, and simple linear propagation can give a band that is too narrow.

The task is to build a tool that predicts the rate of these rare kaon decays, with the full uncertainty propagated, and whose stated band is correct on fresh inputs.

## Why it matters

Flavour physicists compare the prediction with measurements of rare kaon decays to test the Standard Model. On day one, a group could change one input and see how the prediction and its band move.

## The benchmark

Status: **needed**.

The reference is the published Standard Model prediction for the reference inputs, and a Monte Carlo propagation of the same inputs as the reference for the coverage test. Fresh input sets are drawn after the tool is frozen. The harness reports the central value, and the coverage of the stated band against the reference propagation.

Timing is measured on one 64-core CPU node for one prediction with full propagation.

## What exists today

Published predictions of these decays are made by experts with careful treatment of the uncertainties, and open packages compute them with the same inputs. Their uncertainty bands are usually propagated by linear error analysis, and the coverage of these bands for correlated inputs has been studied only in some cases. A tool with a checked coverage for fresh inputs is not yet standard.

## Where to start

Implement the published prediction for the reference inputs and check its central value. Propagate the uncertainties by linear error analysis and by Monte Carlo sampling, and compare the two bands on random input sets. Then choose the propagation method that gives the correct coverage, and check it on inputs drawn after the tool is frozen.

## What counts

A solution meets the target if its central value agrees with the published value within 1 %, its band has the stated coverage, and it meets the timing goal. Partial credit is given for a tool that reproduces the central value and reports the coverage of its band, with the coverage failure reported if the goal is not met.
