---
id: charged-particle-evaluation-medical-isotopes
title: Charged-particle cross-section evaluation for isotope production
short: An evaluated set of proton- and deuteron-induced cross sections that tells producers how much of a medical isotope they will make.
field: nuclear
tags:
- charged-particle
- isotope-production
- medical-isotopes
- evaluation
- cross-sections
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Producers could plan the yield of diagnostic and therapeutic isotopes from a cyclotron with an evaluated, uncertainty-tagged cross section, rather than from scattered data.
target:
- metric: Proton-induced production cross sections vs. measured data for a set of medical isotopes, proton energies from threshold to 70 MeV
  goal: Within 15% for ≥ 80% of points
- metric: Wall time for one evaluated reaction channel with uncertainties, one 64-core CPU node
  goal: ≤ 24 hours
- metric: 'Test: the evaluation predicts held-out measured yields, and the stated uncertainty covers them'
  goal: ≥ 90% of yields inside the stated band
compute: Reaction-model runs and fits for each channel, many parameter sets for the uncertainty. Needs a charged-particle reaction code, the measured data, and a fitting framework.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Medical isotopes for imaging and therapy are often made in cyclotrons, by bombarding a target with protons or deuterons. The yield of the wanted isotope depends on the production cross section and on the impurities that come with it. Measured data for these reactions are scattered across many energies and targets, and some channels have few data at all. Reaction models can fill gaps, but their errors at low and high energies are large, and they strongly affect how much isotope is produced and at what purity. The problem asks for an evaluation for a set of medical isotopes that combines models and data, gives uncertainties, and predicts held-out yields within the stated band.

## Why it matters

Radiopharmacy and cyclotron production groups would use the evaluation to plan production runs and to set target and beam conditions. On day one, a user looks up the cross section for one isotope and computes the expected yield for a target thickness and beam energy.

## The benchmark

Status: **needed**.

Reference values are measured production cross sections and thick-target yields for a set of medical isotopes produced by protons, from published experiments. The benchmark fixes the isotopes and the energy range before the freeze. A held-out set of isotopes and measured yields, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports agreement with the measured curves, the band coverage for the yields, and the run time on one 64-core CPU node.

## What exists today

Production cross sections for many medical isotopes have been measured and evaluated for proton and deuteron beams, and in some cases the evaluations are used in production planning. Coverage is uneven across isotopes and energies, and the impurity channels are often less well known. Reaction models give useful guidance but are not always accurate at the low-energy end. Open evaluations with uncertainty bands are not standard across the set.

## Where to start

Pick one medical isotope with a dense set of measured proton cross sections, and fit a reaction model to the data over its energy range. Compute the thick-target yield for a standard target, and compare with measured yields. Add the uncertainty from the model parameters, and check the coverage of held-out yields. Then extend to two more isotopes, including one with a known impurity channel, and document each choice.

## What counts

The target is met when at least 80% of held-out cross-section points are within 15%, at least 90% of measured yields fall inside the stated band, and an evaluated channel fits the time limit. Partial credit goes to a correct evaluation for one isotope, with the impurity channel documented.
