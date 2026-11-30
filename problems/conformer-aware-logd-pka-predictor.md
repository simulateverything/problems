---
id: conformer-aware-logd-pka-predictor
title: Ionisation and fat-water balance of drugs, predicted with 3D shape
short: An open tool that predicts how charged a molecule is at body pH and how it splits between fat and water, using its 3D shape.
field: biology
tags:
- logd
- pka
- ionisation
- lipophilicity
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could predict a molecule's charge and fat-water balance together, which decides much of its absorption and spread through the body.
target:
- metric: Mean absolute error of logD at pH 7.4, against measured values for molecules released after the code is frozen
  goal: ≤ 0.5 log units
- metric: Mean absolute error of the most basic and most acidic pKa values, against measured values on the same blind set
  goal: ≤ 0.6 pKa units
- metric: Time per molecule with up to 20 conformers, one 8-core CPU node
  goal: ≤ 10 s
compute: Training the model and the conformer step needs a few hundred CPU-hours on public data. Predictions run in seconds per molecule.
starting_points:
- name: RDKit
  url: https://www.rdkit.org
  note: Open toolkit that generates conformers and computes descriptors.
- name: Therapeutics Data Commons
  url: https://tdcommons.ai
  note: Public collection of ADMET datasets, including lipophilicity.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Whether a molecule carries a charge at body pH and how it divides between fat and water shape much of its behaviour in the body. Those two quantities, the acid and base strengths and the logD value that combines charge with fat solubility, are measured early in most drug projects. They are cheap to predict roughly and hard to predict well.

Charge depends on the local chemistry around each ionisable group, and that can shift when nearby atoms form hydrogen bonds or when the molecule folds. Most predictors look at a flat structure and miss that. Measured pKa and logD values also vary between labs, and the data sets are often small for unusual groups.

The problem asks for an open predictor that takes a molecule, samples its shapes, and returns the pKa values for each ionisable group and the logD at body pH. It should use the shape where it matters, and it should flag groups it cannot assign with confidence.

## Why it matters

Med chem teams use logD and pKa to decide how a molecule will be absorbed and how far it will spread. On day one, a team would score a candidate series and pick the members that sit in the target logD range for oral absorption.

## The benchmark

Status: **needed**.

Reference values are measured results published in public collections. Training uses public pKa and lipophilicity datasets, with measurement methods recorded, such as those in Therapeutics Data Commons. Scoring uses a blind set of measurements released after the predictor was frozen, held back by the benchmark keepers. The harness reports logD and pKa errors, and the time per molecule on one 8-core CPU node, with a check on flexible molecules.

## What exists today

Open pKa and logD predictors exist, including empirical and fragment-based methods, and some use conformers. Typical errors for logD are around half a log unit for common chemistry, and they grow for unusual groups and flexible molecules. Shape effects on charge are included in only a few tools, and rarely tested on new data.

## Where to start

Compute a small conformer set for each molecule, and use fragment-level pKa estimates with a correction learned from conformer features. Predict logD from the charge-weighted partition estimate, and test it against held-out logD data. Flag any ionisable group whose estimate varies strongly between conformers.

## What counts

Full credit needs the logD, pKa and runtime targets on the blind set. Partial credit goes to a predictor that meets the logD target on common chemistry and flags the flexible molecules where the estimate is uncertain.
