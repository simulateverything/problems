---
id: light-ion-dosimetry-cross-sections-evaluation
title: Light-ion cross-section evaluation for accelerator dosimetry
short: An evaluated set of cross sections for proton and deuteron reactions used to measure beam doses at accelerators.
field: nuclear
tags:
- dosimetry
- light-ions
- accelerators
- nuclear-data
- cross-sections
difficulty: 33
benchmark: needed
status: open
reviewed: false
unlocks: Dose measurements at accelerators could be checked with evaluated monitor reactions that carry uncertainties, which reduces the error in beam calibration.
target:
- metric: Evaluated monitor-reaction cross sections vs. measured data for a set of dosimetry reactions, proton energies up to 70 MeV
  goal: Within 5% for ≥ 80% of points
- metric: Wall time for one evaluated monitor reaction with uncertainties, one 64-core CPU node
  goal: ≤ 6 hours
- metric: 'Test: the evaluation reproduces the recommended values of a published dosimetry reference for the test reactions'
  goal: Within stated uncertainty for ≥ 90% of reactions
compute: 'Light to moderate: fits and reaction-model runs for each monitor reaction. Needs measured data and a reaction code.'
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Accelerator beams are often measured by activating small foils of known metals. The amount of each product tells us the beam fluence, but only if the cross sections of the monitor reactions are known well. Several reactions are used as standards, and their recommended values are updated from time to time. Measurements disagree at some energies, and the uncertainties must be carried through to the dose. The problem asks for an evaluation of the standard monitor reactions that fits the measured data with honest uncertainties, and that agrees with the recommended values where they are reliable.

## Why it matters

Accelerator physics and dosimetry groups would use the evaluation to calibrate beams and to report doses with traceable uncertainties. On day one, a user takes a foil activation measurement, looks up the monitor cross section, and gets the fluence with its uncertainty.

## The benchmark

Status: **needed**.

Reference values are measured monitor-reaction cross sections for proton and deuteron beams, and the recommended values from a published dosimetry reference for the same reactions. The benchmark fixes the reactions and energy ranges before the freeze. A held-out set of reactions, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports agreement with the measured and recommended values, and the run time on one 64-core CPU node.

## What exists today

Standard monitor reactions have recommended cross sections that are widely used in accelerator practice. They are based on evaluations of measured data, with careful uncertainty analyses. The evaluations are updated periodically, and the uncertainty budgets are not always available in open form. An open, reproducible evaluation with the same reactions is not common.

## Where to start

Choose one standard monitor reaction with many measurements, and fit a simple model to the data over its energy range. Compare the result with the recommended values and the data. Add the uncertainty from the data and the model, and check the band against held-out measurements. Then extend to the other standard reactions, checking the threshold regions and the energies where the data disagree. Document each choice.

## What counts

The target is met when at least 80% of held-out cross-section points are within 5%, the evaluation agrees with the recommended values for at least 90% of reactions within uncertainty, and a reaction fits the time limit. Partial credit goes to a correct evaluation for one monitor reaction, with its uncertainty budget documented.
