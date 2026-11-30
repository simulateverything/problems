---
id: inclusive-b-decay-ope-rates
title: Inclusive B decay rates from the operator product expansion
short: Some B-meson decays are measured by adding up all the final states, and this tool predicts those inclusive rates from quark-level theory.
field: particle
tags:
- inclusive decays
- operator product expansion
- b decays
- ckm element
- heavy quark
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: The magnitude of the CKM elements from inclusive decays could be fitted with a consistent theory prediction, which would sharpen the test of quark mixing.
target:
- metric: Agreement of the predicted inclusive semileptonic decay rate with the published reference calculation for the reference inputs, measured as the relative difference
  goal: ≤ 1 %
- metric: Agreement of the predicted lepton-energy spectrum moments with a reference expansion on 10³ fresh sets of heavy-quark inputs, measured as the maximum difference in units of the stated uncertainty
  goal: ≤ 0.2σ
- metric: Wall time for one rate with all corrections, one 64-core CPU node
  goal: ≤ 30 s
compute: A workstation and the reference expansions of the published calculations. An attempt is a year or more of work by a team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

B mesons decay into many final states, and the sum of all of them is called the inclusive rate. The sum is easier to predict than individual exclusive decays, because the quark-level calculation applies directly. Using the operator product expansion, the rate is written as a series in the inverse of the heavy-quark mass, with coefficients that depend on the quark masses and on non-perturbative parameters.

The inputs are extracted from measurements of the decay spectra, and the extraction is sensitive to how the corrections are included. The results for the magnitude of the CKM element that governs these decays differ depending on the choice of inputs. A full calculation must include higher-order corrections and their uncertainties, which makes the prediction hard to reproduce.

The task is to build a tool that predicts the inclusive semileptonic decay rate and the spectrum moments with all corrections, and that agrees with a reference expansion on fresh sets of inputs.

## Why it matters

Flavour physicists use these predictions to extract the magnitude of a CKM element, which is needed to test quark mixing. On day one, a group could feed in its input values and see the predicted rate with its corrections.

## The benchmark

Status: **needed**.

The reference is the published calculation of the inclusive rate and the spectrum moments, and the reference expansion for the moments. Fresh sets of heavy-quark inputs are drawn after the tool is frozen. The harness reports the rate against the published value and the moments against the reference expansion.

Timing is measured on one 64-core CPU node for one rate with all corrections.

## What exists today

The operator product expansion for inclusive B decays is well developed, and the published calculations are carried out by a small number of expert groups. Their codes are not generally available as open tools. Fast open implementations that reproduce these calculations on fresh inputs are not yet common, and the higher-order terms are not all known.

## Where to start

Reproduce the leading-order rate for the reference inputs, and check it against the published value. Then add the known corrections, one at a time, and check each step against the reference expansion. Build the spectrum moments on the same inputs. Test the tool on sets of inputs drawn after it is frozen, and time one full evaluation.

## What counts

A solution meets the target if its rate is within 1 % of the published value, its moments agree with the reference within 0.2σ, and it meets the timing goal. Partial credit is given for a tool that reproduces the leading-order rate and the leading corrections, with the missing corrections reported.
