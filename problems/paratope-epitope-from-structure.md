---
id: paratope-epitope-from-structure
title: Predicting the binding patch on an antibody and its target
short: A fast tool that marks which parts of an antibody and its target touch each other, using only their structures.
field: biology
tags:
- epitope
- paratope
- antibody
- interface
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Lab teams could plan mutagenesis and epitope mapping on a computer first, saving months of trial and error.
target:
- metric: Area under the ROC curve for paratope residues on antibody structures released after the code is frozen, against experimental contacts
  goal: ≥ 0.85
- metric: Area under the ROC curve for epitope residues on the same blind set, against experimental contacts
  goal: ≥ 0.75
- metric: Runtime per antibody-antigen pair, one 8-core CPU node
  goal: ≤ 1 min
compute: Training on several thousand complexes takes a few GPU-days. Inference is light enough for a laptop-class machine.
starting_points:
- name: Protein Data Bank
  url: https://www.rcsb.org
  note: Experimental complexes provide the contact labels.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When an antibody binds its target, only some of its surface residues touch the target. The ones that do are the paratope, and the matching patch on the target is the epitope. Knowing both tells a lab which residues to change, and which region of the target a new antibody is likely to recognise.

Predicting these patches from structure alone is harder than it sounds. Surface residues are often not in contact, the contact pattern changes with the partner, and the same antigen can be bound at several sites. Sequence-based guesses are weaker still, because they cannot see the fold.

The problem asks for a tool that takes an antibody structure and an antigen structure, possibly predicted rather than measured, and returns a per-residue score for paratope and epitope membership. It should work when the inputs are predicted, since that is the usual situation for a new target.

## Why it matters

Antibody engineers and vaccine teams use epitope maps to pick target regions and to decide which mutations to test. On day one, a team would run the tool on its candidate antibodies and rank the predicted epitopes for a planned binding assay.

## The benchmark

Status: **needed**.

Reference labels come from experimental antibody-antigen complexes in the Protein Data Bank. Residues are labelled as contact or non-contact using a fixed distance cut-off. The model is trained on structures deposited before a set date and scored on those deposited after, so the test set is blind. The final score uses a blind set held by the benchmark keepers. Metrics are ROC area for each side. Speed is measured on one 8-core CPU node, and the harness reruns the tool on predicted antigen structures to check robustness.

## What exists today

Antibody-specific tools and general interface predictors give usable paratope and epitope guesses, but published accuracy varies a lot between datasets, and most tools were tested on few targets. Accuracy falls when the antigen structure is predicted rather than measured. Several models are open, but few are maintained and checked against blind sets. Lab-grade reliability is not yet established.

## Where to start

Build a residue-graph model from the antibody and antigen structures, with edge features from distance and orientation. Train on a balanced sample, since contacts are rare. Use the predicted-structure robustness check as early validation, and ensemble over several predicted antigen models. Report calibrated probabilities, not raw scores.

## What counts

Full credit needs both ROC targets on the blind set and the runtime target on the stated hardware. Partial credit goes to a tool that meets the paratope target alone, with a clear report of which cases it fails.
