---
id: nonleptonic-b-decay-amplitudes
title: Hadronic amplitudes for non-leptonic B decays beyond factorisation
short: B mesons decay into pairs of lighter mesons, and this tool computes the decay amplitudes and CP asymmetries that are hardest to predict.
field: particle
tags:
- non-leptonic decays
- cp asymmetry
- b decays
- qcd factorisation
- hadronic amplitudes
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: CP asymmetries in B decays to two hadrons could be predicted with controlled uncertainties, which would let them test quark mixing and search for new phases.
target:
- metric: Agreement of the predicted branching ratios of a set of B to two-meson decays with the published measurements, measured as the mean difference in units of the experimental uncertainty
  goal: ≤ 1σ
- metric: Agreement of the predicted direct CP asymmetries with the published measurements for the same decays, measured as the mean difference in units of the experimental uncertainty
  goal: ≤ 1σ
- metric: Wall time for one set of predictions with uncertainties, one 64-core CPU node
  goal: ≤ 1 h
compute: A cluster of CPU nodes, the published measurements of the decays, and a numerical code for the hadronic inputs. An attempt is a multi-year effort by a team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A B meson can decay into two lighter mesons, for example two pions or a kaon and a pion. These decays are a rich source of information about quark mixing, because the amplitudes for different decay paths interfere. When the interference involves a different phase, the decay and its antiparticle differ in rate. This CP asymmetry is a direct probe of the phases in the Standard Model and of any new ones.

Predicting these amplitudes requires quark-level physics and hadronic physics together. Factorisation gives a controlled leading result, but corrections that do not factorise are important and hard to compute. Their size is uncertain, and different treatments give different predictions for the same decay.

The task is to build a tool that predicts the branching ratios and CP asymmetries of a set of two-meson B decays with their uncertainties, and that agrees with the published measurements within their experimental errors.

## Why it matters

Flavour physicists use these decays to extract quark-mixing phases and to search for new CP violation. On day one, a group could enter the decay set it studies and compare the predicted asymmetries with the measurements.

## The benchmark

Status: **needed**.

The reference is the published measurements of the branching ratios and direct CP asymmetries of the chosen decays, with their experimental uncertainties. Predictions are compared with these values, and fresh decay inputs are drawn after the tool is frozen for the final test. The harness reports the mean difference in units of the experimental uncertainty for each quantity.

Timing is measured on one 64-core CPU node for one set of predictions.

## What exists today

Published factorisation-based calculations predict many of these decays, and some groups compute the non-factorising corrections with their own codes. The uncertainties from these corrections are large for the direct CP asymmetries, and the predictions differ between published treatments. A tool that predicts a broad set of decays with controlled uncertainties, and agrees with the measurements, is not yet established.

## Where to start

Start with the factorised prediction for a few decays and compare its branching ratios with the published measurements. Add the leading non-factorising corrections, and see how much the asymmetries move. Study the size of the uncertainties from these corrections, and check the predictions on decays not used to set them. Extend to more decays and test on decays held out until the tool is frozen.

## What counts

A solution meets the target if its branching ratios and asymmetries agree with the measurements within 1σ on average, and it meets the timing goal. Partial credit is given for a tool that agrees on the branching ratios, with the asymmetry comparison reported.
