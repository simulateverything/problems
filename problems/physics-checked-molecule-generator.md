---
id: physics-checked-molecule-generator
title: Generated drug-like molecules that pass physical checks
short: A generator that proposes new drug-like molecules and rejects any whose 3D shape is physically strained or unrealistic.
field: biology
tags:
- generative models
- molecules
- 3d shape
- strain energy
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Design teams could fill their screening pipeline with new candidates that are physically sensible, instead of many that fall apart when modelled in 3D.
target:
- metric: Fraction of generated molecules whose lowest-energy 3D conformer has strain below a threshold, against a reference quantum-chemical strain calculation
  goal: ≥ 95%
- metric: 'Novelty: fraction of generated molecules not in the training set and not in a public reference library, held-out evaluation'
  goal: ≥ 80%
- metric: Time to generate and check 10,000 molecules, one H100 GPU plus one 16-core CPU node
  goal: ≤ 12 h
compute: Training the generator and building the physics check needs thousands of GPU-hours. Generation runs in hours.
starting_points:
- name: RDKit
  url: https://www.rdkit.org
  note: Open cheminformatics toolkit for molecule handling, conformers and force field strain.
- name: xtb
  url: https://github.com/grimme-lab/xtb
  note: Open semi-empirical quantum code for checking strain on generated conformers.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Generative models can propose new molecules at high speed, but many of their outputs are chemically odd. Some have strained rings, impossible shapes, or bonds that would break in water. A model that only learns the pattern of drug-like structures can produce molecules that look right on paper and fail at the first physical check.

Adding a physics check is possible but slow. Full quantum calculations are too costly for every candidate, and cheap force fields miss strain that matters. A check that is too strict throws away good ideas, and one that is too loose lets through strained shapes that waste time later.

The problem asks for a generator that proposes new drug-like molecules and a fast physics check that screens each one before it leaves the pipeline. The checks should agree with a higher-accuracy reference on fresh molecules, and the generator should still produce novel, varied structures.

## Why it matters

Medicinal chemistry teams use generators to widen the set of structures they consider. On day one, a team would generate a batch of candidates around a lead series and send the physically checked ones to a docking or property step.

## The benchmark

Status: **needed**.

Reference strain values come from quantum-chemical conformer calculations on generated molecules, made with an open code such as xtb or a DFT code at a fixed level of theory. Training uses public molecule collections, and the final check runs on a blind set of molecules generated after the code is frozen. The harness reports the fraction that pass the strain check, novelty against a fixed reference library, and runtime on one H100 GPU and one 16-core CPU node.

## What exists today

Open generative models for molecules are common, and some are combined with rule-based filters. Physics checks are usually limited to force-field strain, which can miss strain that a quantum calculation would catch. Trade-offs between novelty and validity are often reported without a physical reference, so they can look better than they are.

## Where to start

Train a graph or string generator on drug-like molecules, then use a fast force field to filter conformers. Calibrate the strain threshold on a set of molecules with quantum-chemical strain values, and apply a semi-empirical check to the ones near the threshold. Report novelty against a fixed reference library, not the training set alone.

## What counts

Full credit needs the strain, novelty and runtime targets on the blind set. Partial credit goes to a generator that meets the strain target and reports novelty honestly, even if it misses the novelty target.
