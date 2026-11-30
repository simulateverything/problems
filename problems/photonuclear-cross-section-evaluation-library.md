---
id: photonuclear-cross-section-evaluation-library
title: Photonuclear cross-section evaluation for a data library
short: An evaluated set of photon-induced reaction cross sections, combining models with measured data, for use in radiation transport.
field: nuclear
tags:
- photonuclear
- gamma-rays
- evaluation
- nuclear-data
- radiation
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Transport codes for high-energy photons could use evaluated photonuclear data, which matter for shielding of accelerators and for medical beams.
target:
- metric: Evaluated photoneutron and photoproton cross sections vs. measured data, target nuclei with mass numbers 9 to 209, photon energies up to 30 MeV
  goal: Within 10% for ≥ 80% of points
- metric: Wall time for one evaluated target, one 64-core CPU node
  goal: ≤ 12 hours
- metric: 'Test: the giant-resonance peak positions and strengths reproduce the measured values for the reference nuclei'
  goal: ≤ 0.3 MeV and ≤ 10% respectively
compute: Model calculations and fits for each target nucleus, on a CPU node. Needs a reaction model, measured photonuclear data, and a fitting framework.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a photon of high energy hits a nucleus, it can knock out nucleons or break the nucleus apart. These photonuclear reactions matter for the shielding of electron accelerators and for the dose from high-energy photon beams. Measured data exist for a limited number of targets, mostly for the giant dipole resonance, and models must fill the rest. Evaluated libraries for these reactions are fewer and less well covered than neutron libraries. The problem asks for an evaluation that combines a reaction model with measured data for a wide range of targets, with uncertainties, and that reproduces the main giant-resonance features.

## Why it matters

Accelerator shielding and radiation-physics groups would use the evaluation to estimate neutron yields and activation from high-energy photons. On day one, a user looks up the photoneutron cross section for a target and feeds it into a shielding calculation.

## The benchmark

Status: **needed**.

Reference values are measured photonuclear cross sections for targets with mass numbers 9 to 209, and the measured giant-resonance parameters of the reference nuclei. The benchmark fixes the targets and the model before the freeze. A held-out set of targets, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports agreement with the measured curves, the resonance parameters, and the run time on one 64-core CPU node.

## What exists today

Photonuclear data have been evaluated for a number of targets, and models describe the giant resonance well. Coverage for the full mass range is incomplete, and the uncertainties in the higher-energy region are large. Evaluated photonuclear libraries are available in some projects, but their methods and coverage differ. An open evaluation with a consistent model and uncertainty treatment is not standard.

## Where to start

Choose one medium-mass target with dense measured photoneutron data. Fit the giant-resonance parameters with a standard model, and compare the curve with the data. Add the higher-energy reactions, checking the threshold behaviour. Extend to a few other targets across the mass range, and compare the parameters with systematic trends. Document the fitting choices, and report the uncertainty from the model parameters.

## What counts

The target is met when at least 80% of held-out points are within 10% of measurement, the resonance parameters for the reference nuclei agree within the stated goals, and an evaluated target fits the time limit. Partial credit goes to a correct evaluation for one target nucleus, with the giant-resonance fit documented.
