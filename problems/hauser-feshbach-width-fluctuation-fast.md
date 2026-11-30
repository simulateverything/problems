---
id: hauser-feshbach-width-fluctuation-fast
title: Fast Hauser-Feshbach model with width fluctuation corrections
short: A fast statistical model for reactions through a compound nucleus, with a correction for the random size of the resonances.
field: nuclear
tags:
- hauser-feshbach
- compound-nucleus
- width-fluctuation
- statistical-model
- cross-sections
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Reaction cross sections across the chart could be computed with the width fluctuation correction included, which makes predictions reliable at lower energies.
target:
- metric: Neutron and proton emission cross sections vs. measured data, target nuclei with mass numbers 40 to 200, energies up to 20 MeV
  goal: Within 10% for ≥ 80% of points
- metric: Wall time for a full cross section set for one target, one 64-core CPU node
  goal: ≤ 5 min
- metric: 'Test: the width fluctuation factor reduces to the known limits at high and low energy'
  goal: Pass
compute: Sums over many spins, parities and excitation energies for each target. Needs a CPU node and a set of level density and transmission inputs.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

At moderate energies, a nucleus formed in a reaction is a compound state with many overlapping levels. The Hauser-Feshbach model treats the decay of this state statistically, using the transmission of each outgoing channel. Fluctuations in the widths of the resonances change the average cross sections, and a correction is needed at low energies. Standard codes include an approximate correction, and results depend on the level densities used. The problem asks for a fast model that includes a tested width fluctuation correction, gives cross sections across a range of targets, and reports how much each input contributes.

## Why it matters

Nuclear data evaluators and reactor and astrophysics groups use these cross sections where measurements are missing. On day one, a user computes the neutron emission cross section for a target and compares it with a measured curve.

## The benchmark

Status: **needed**.

Reference data are measured neutron and proton emission cross sections for target nuclei with mass numbers 40 to 200, and the analytic limits of the width fluctuation factor. The benchmark fixes the target set and the energy range before the freeze. A held-out set of targets, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports the cross-section agreement and run time on one 64-core CPU node.

## What exists today

Statistical reaction codes are widely used and give useful cross sections for many nuclei. Their width fluctuation corrections are usually approximate, and their results depend on the inputs for level densities and transmissions. Users often tune these inputs to data for one nucleus and then apply them elsewhere. A fast, tested correction with a clear error statement is not common in open tools.

## Where to start

Take one target with a rich set of measured cross sections, and compute the Hauser-Feshbach cross sections without the correction. Add the width fluctuation factor in a standard form, and check its limits at high and low energy. Compare the results with the measured curves, and record which inputs matter most. Extend to a set of targets across the mass range, and time each step. Report the spread from the inputs as the uncertainty.

## What counts

The target is met when at least 80% of held-out cross-section points are within 10% of measurement, the limits hold, and the run takes under five minutes. Partial credit goes to correct results for one target mass region, with the input sensitivity reported.
