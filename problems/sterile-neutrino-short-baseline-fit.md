---
id: sterile-neutrino-short-baseline-fit
title: Sterile-neutrino fit to short-baseline data with flux uncertainties
short: Some short-baseline experiments see more neutrinos than expected, and this tool tests whether an extra, sterile neutrino explains them while including the flux uncertainties.
field: particle
tags:
- sterile neutrino
- short baseline
- global fit
- flux uncertainty
- anomaly
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: The question of whether a sterile neutrino exists could be answered by one consistent fit that includes the flux uncertainties, rather than by comparing experiments one at a time.
target:
- metric: Agreement of the best-fit sterile mixing and mass with the published fit of the same data, measured as the difference in units of the uncertainty
  goal: ≤ 0.2σ
- metric: Agreement of the χ² difference between the sterile and the three-flavour hypotheses with the published fit, on 100 fresh pseudo-data sets
  goal: ≤ 0.5 units of χ²
- metric: Wall time for one full fit with all short-baseline data sets, one 64-core CPU node
  goal: ≤ 12 h
compute: A CPU cluster, the public likelihood inputs of the short-baseline experiments, and the published fit results. An attempt is a multi-year effort by a team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Several short-baseline experiments have reported results that do not match the three-flavour prediction. A possible explanation is a fourth, sterile neutrino that mixes with the others and changes the oscillation at short distances. The evidence depends on how the fluxes of the neutrino sources are predicted, because the flux uncertainty is comparable to the effect.

The analysis must combine several experiments with different sources, detectors and energies. Some of their uncertainties are correlated, and the reactor flux prediction has been revised in recent years. A fit that treats these inputs in a simplified way can give a wrong significance.

The task is to build a sterile-neutrino fit that combines the short-baseline data with correlated flux uncertainties, and that reproduces the published fit of the same data.

## Why it matters

Neutrino physicists use these fits to judge whether the sterile neutrino explanation is supported by the data. On day one, a group could add its own experiment's likelihood and see how the significance changes.

## The benchmark

Status: **needed**.

The reference is the published sterile-neutrino fit of the same short-baseline data. Pseudo-data sets are generated after the code is frozen, and used for the χ² comparison. The harness reports the best-fit parameters, the difference in χ² between the two hypotheses, and the time for one full fit on one 64-core CPU node.

## What exists today

Published short-baseline fits combine reactor, accelerator and radioactive-source data, and they show tension with the three-flavour prediction. The significance depends on the flux treatment and on which experiments are included. An open fit with correlated flux uncertainties that reproduces the published results is not yet widely available.

## Where to start

Reproduce the published three-flavour and sterile fits for a single experiment, and check the χ² difference against the published value. Add the reactor flux treatment with its correlations, and check the result against the published fit. Then combine two or three experiments, and extend to the full data set. Test the combined fit on pseudo-data generated after it is frozen, and time one full fit.

## What counts

A solution meets the target if its best-fit parameters and χ² difference agree with the published fit within the stated margins, and it meets the timing goal. Partial credit is given for a fit of a single experiment that reproduces the published result, with the combination reported.
