---
id: rna-3d-structure-from-sequence
title: Three-dimensional RNA shapes predicted from sequence
short: An open tool that predicts the full three-dimensional shape of an RNA molecule from its sequence, with no experiment needed.
field: biology
tags:
- rna
- 3d structure
- structure prediction
- nucleic acids
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Biologists and drug teams could see the shape of an RNA they have only sequenced, and choose which part to target with a small molecule.
target:
- metric: RMSD of predicted RNA backbones of 50 to 150 nucleotides, against experimental structures released after the code is frozen
  goal: ≤ 4 Å median
- metric: Fraction of held-out RNAs where the top model has a correct base-pair network, against experimental structures
  goal: ≥ 70%
- metric: Wall time for a 100-nucleotide RNA, one H100 GPU
  goal: ≤ 30 min
compute: Training a 3D RNA predictor needs thousands of GPU-hours and a curated structure set. A single prediction should take under an hour.
starting_points:
- name: ViennaRNA
  url: https://github.com/ViennaRNA/ViennaRNA
  note: Open secondary structure package, a standard base for the base-pair network step.
- name: RNAcentral
  url: https://rnacentral.org
  note: Large public collection of RNA sequences, useful for training and for family splits.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

RNA is a chain of four letters, like DNA, but it folds into complicated three-dimensional shapes. Those shapes let it act as a switch, a catalyst, or a scaffold, and they are often the surface a drug would target. Knowing the shape helps decide which part of an RNA can be bound, and by what.

Predicting RNA shapes is harder than predicting proteins. There are far fewer experimental RNA structures, so models have less to learn from. RNA is also very flexible, and the same sequence can take several shapes. Tools that predict the base-pairing pattern are fairly good, but turning that pattern into an accurate three-dimensional model is where most methods fail.

The problem asks for an open tool that takes an RNA sequence and returns a set of three-dimensional models, ranked by confidence. The models should have the right base pairs and a backbone close to the experimental shape. The tool should also flag the regions it is unsure of.

## Why it matters

Structural RNA biology groups and small-molecule drug teams want to see RNA targets in three dimensions before they screen for binders. On day one, a team would model a viral or disease-linked RNA and pick the pocket-like regions to test in an assay.

## The benchmark

Status: **needed**.

Reference structures are experimental RNA structures from the Protein Data Bank, split by deposition date and by RNA family from Rfam. The model is frozen before the held-out structures are released, and a blind set held back by the benchmark keepers gives the final score. The harness reports backbone RMSD, base-pair network accuracy and wall time on one H100 GPU.

## What exists today

Open secondary structure predictors are mature and widely used, but they give only the base-pair pattern. Three-dimensional RNA prediction tools exist, including template-based and some learned approaches. Their models are usually accurate for small or well-studied RNAs, and they are far less reliable for long or unusual RNAs. Few tools report calibrated confidence for each region.

## Where to start

Start from a secondary structure predictor to get the base-pair network, then build three-dimensional models with a fragment-assembly or learned model. Use family-level splits to keep test RNAs unlike training. Add a confidence estimate per nucleotide. Validate the base-pair step first, because errors there propagate to the 3D model.

## What counts

Full credit needs the RMSD and base-pair targets on the blind set, with the runtime target on one H100. Partial credit goes to a tool that gets the base-pair network right for most held-out RNAs and reports which regions are uncertain.
