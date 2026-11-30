---
id: reactor-antineutrino-spectrum-model
title: Fast model of the reactor antineutrino spectrum with uncertainties
short: Nuclear reactors emit a very large number of antineutrinos, and this tool predicts their energy spectrum and its uncertainty for a given reactor fuel history.
field: particle
tags:
- reactor neutrinos
- antineutrino flux
- spectrum model
- fission
- uncertainty
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Reactor experiments could predict their expected spectrum for any fuel history quickly, which would sharpen the test of mixing parameters at short distances.
target:
- metric: Agreement of the predicted spectrum with the measured reactor antineutrino spectrum of one published experiment, measured as the χ² per bin divided by the number of bins
  goal: ≤ 1.2
- metric: Agreement of the predicted per-bin uncertainty with the published uncertainty of the same experiment, measured as the ratio in each bin
  goal: within 20 % of 1
- metric: Wall time to produce the spectrum for one fuel history with uncertainties, one 64-core CPU node
  goal: ≤ 10 s
compute: A workstation and the published fission yield and spectrum data. An attempt is a few months of work.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A nuclear reactor produces antineutrinos when its fission products decay. The energy spectrum of these antineutrinos depends on which isotopes are fissioning, and this changes as the fuel is used. Short-baseline reactor experiments compare the measured spectrum with a prediction, and they use the prediction to search for oscillation at short distances.

The prediction is built from the fission yields and the beta-decay spectra of many isotopes, and the uncertainties in these inputs are large and correlated. Some of the published predictions have been found to disagree with measured spectra, and the disagreement has been difficult to explain. Each experiment needs the prediction for its own fuel history, and building it from the raw data is slow.

The task is to build a fast spectrum model that takes a fuel history, returns the antineutrino spectrum, and gives an uncertainty that is consistent with the published uncertainties of a reference experiment.

## Why it matters

Reactor experiments use this prediction to compare their data with the expected spectrum. On day one, a group could enter its fuel history and check the predicted spectrum against its own measurement.

## The benchmark

Status: **needed**.

The reference is the measured antineutrino spectrum and the published per-bin uncertainties of one reactor experiment. The fuel histories used for the final test are generated after the model is frozen. The harness reports the χ² of the prediction against the measured spectrum, and the ratio of the predicted uncertainty to the published one in each bin.

Timing is measured on one 64-core CPU node for one fuel history.

## What exists today

Reactor antineutrino spectrum models are built from the beta-decay data of fission products, and they are used by all reactor experiments. Some published models show a disagreement with measured spectra in the 5 to 7 MeV region, and the cause is still discussed. The uncertainties are often treated as uncorrelated, and a fast open model with consistent correlated uncertainties is not yet widely available.

## Where to start

Gather the fission yield and beta-decay data for the main isotopes, and build a spectrum for one fuel composition. Compare its shape with a published measured spectrum, and find the bins where it disagrees. Add the correlations of the inputs, and compare the predicted uncertainty per bin with the published one. Extend to varying fuel histories, and test on histories generated after the model is frozen.

## What counts

A solution meets the target if its χ² per bin is at most 1.2, its uncertainties agree with the published ones within 20 %, and it meets the timing goal. Partial credit is given for a model that matches the shape of the measured spectrum, with the uncertainty comparison reported.
