---
id: disordered-region-binding-site-prediction
title: Finding where disordered regions touch their partners
short: A tool that marks which stretches of a floppy protein are likely to bind another protein, using sequence and structure clues.
field: biology
tags:
- disordered proteins
- binding sites
- linear motifs
- prediction
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could find the short binding stretches in floppy proteins, which are often drug targets, and test them directly.
target:
- metric: Area under the ROC curve for binding residues in disordered regions, on proteins held out by family, against curated binding annotations
  goal: ≥ 0.8
- metric: Precision for predicted binding motifs of 3 to 10 residues, same held-out set
  goal: ≥ 0.4
- metric: Time per protein of 1,000 residues, one 8-core CPU node
  goal: ≤ 5 min
compute: Training on annotated disordered regions takes a few GPU-days. Each protein is quick to score.
starting_points:
- name: DisProt
  url: https://disprot.org
  note: Curated annotations of disordered regions and their binding partners.
- name: ELM
  url: http://elm.eu.org
  note: Database of short linear motifs with curated instances.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many disordered proteins are not floppy all the time. They have short stretches, sometimes only a few residues long, that dock onto partner proteins when needed. These short linear motifs help control signalling and are common in disease-linked proteins. Finding them is hard because they look like ordinary sequence.

Current predictors usually flag disordered regions well, but they are weaker at saying which part of a disordered region actually binds a partner. Motif databases list known examples, but they are incomplete, and many motifs only work in a specific context, such as after a chemical modification.

The problem asks for a tool that takes a protein sequence and returns which residues in its disordered regions are likely to bind a partner, with the motif boundaries marked. It should be tested on protein families it was not trained on, and it should give a score that users can use to pick which motifs to test.

## Why it matters

Cell signalling and drug discovery teams look for these motifs because they are often the surface that small molecules or peptides would target. On day one, a team would scan a list of disease-linked proteins and pick motifs for a binding assay.

## The benchmark

Status: **needed**.

Reference labels come from curated binding annotations for disordered regions in the DisProt database and from motif instances in ELM. Proteins are split by family, so training and test sets share no close relatives. A blind set of recent annotations, held by the benchmark keepers, gives the final score. The harness reports ROC area for binding residues, motif precision, and runtime on one 8-core CPU node.

## What exists today

Disorder predictors are mature and widely used, and some methods mark binding regions within disordered segments. Motif finders recover known short motifs but tend to report many false hits in large proteins. Accuracy drops for motifs that depend on context, and few tools handle modification states. Benchmarks are often built from the same families used for training.

## Where to start

Train a sequence model on disordered segments, with per-residue labels from binding annotations. Add features from evolutionary conservation and from known motif patterns. Use family-level splits in all experiments. Post-filter predicted motifs by length and conservation, and report precision at fixed recall. Keep the model small enough for CPU use.

## What counts

Full credit needs the ROC and precision targets on the blind set, with runtime on the stated node. Partial credit goes to a predictor that meets the ROC target alone, with honest motif precision reported.
