---
id: vibrational-circular-dichroism-prediction
title: Vibrational circular dichroism spectra for chiral molecules
short: Predicts the spectrum that tells left-handed and right-handed versions of a molecule apart, which is how chemists confirm a molecule's absolute 3D shape.
field: chemistry
tags:
- circular-dichroism
- chirality
- vibrational
- spectroscopy
- stereochemistry
difficulty: 56
benchmark: needed
status: open
reviewed: false
unlocks: Natural-product and drug chemists could assign the absolute configuration of a new chiral molecule from its spectrum, without growing a crystal.
target:
- metric: Sign agreement between predicted and measured VCD bands for held-out chiral molecules, fraction of bands
  goal: ≥ 90%
- metric: Mean absolute error of VCD band positions vs measured spectra, held-out molecules
  goal: ≤ 15 cm⁻¹
- metric: Wall time for the full prediction for a 40-atom chiral molecule, including conformer search, one 32-core CPU node
  goal: ≤ 1 day
compute: Needs a conformer search and quantum calculations of vibrational rotational strengths for each low-energy conformer, then a Boltzmann average.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many drugs and natural products are chiral. Their left- and right-handed forms are mirror images, and they can behave very differently in the body. Vibrational circular dichroism measures the small difference in how such a molecule absorbs left and right circularly polarised infrared light. Its sign pattern depends on the 3D shape.

The prediction is hard. The answer depends on a full conformer ensemble, and small errors in relative energies or in the rotational strengths can flip the sign of a band.

The task is to build a tool that predicts VCD spectra for chiral molecules, with conformer searching included, and to show that its signs match measurements on molecules not used in tuning.

## Why it matters

Natural-product chemists and pharmaceutical teams would use it on day one to assign absolute configuration. It is an alternative to crystallography for molecules that do not crystallise, and a check on the shape of a new candidate drug.

## The benchmark

Status: **needed**.

Reference data are measured VCD spectra for chiral molecules from published work, with the solvent and concentration recorded. The benchmark keepers hold out molecules not used in tuning, and include flexible molecules with several conformers. The harness reports band sign agreement and position error on the stated CPU node.

## What exists today

VCD prediction is done in several quantum chemistry packages, following established recipes. It works well for rigid molecules. For flexible molecules, the conformer search and energy ranking are the weak points, and they are often done by hand, so results vary between groups.

## Where to start

Start with a rigid chiral molecule whose VCD spectrum is well measured. Use a fixed conformer search and a standard functional. Check the sign pattern first, then band positions. Then move to flexible molecules and test how much the answer depends on the conformer cut-off. Record every step, so that a result can be repeated by someone else.

## What counts

Meets the target if the sign and position lines both hold on held-out molecules on the stated node. Partial credit goes to a tool that gets the signs right for rigid molecules, with flexible ones reported separately.
