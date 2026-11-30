---
id: antibody-cdr-loop-conformation-predictor
title: Predicting the shape of antibody binding loops
short: A tool that predicts the three-dimensional shape of the flexible loops that antibodies use to grip their targets.
field: biology
tags:
- antibody
- cdr loops
- loop modelling
- structure
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Antibody designers could check the shape of each loop before ordering sequences, which cuts the number of variants they need to test.
target:
- metric: Median backbone RMSD of CDR-L1, L2, L3, H1 and H2 loops on antibodies deposited after the code is frozen, against experimental structures
  goal: ≤ 1.5 Å
- metric: Median backbone RMSD of CDR-H3 loops on the same blind set, against experimental structures
  goal: ≤ 2.5 Å
- metric: Time per antibody sequence, one 8-core CPU node
  goal: ≤ 30 s
compute: A knowledge-based method needs a loop library and a few CPU-days to build. Each prediction takes seconds.
starting_points:
- name: Protein Data Bank
  url: https://www.rcsb.org
  note: Source of experimental antibody structures with labelled CDR loops.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Antibodies grip their targets with six flexible loops, three on each chain. Five of them fall into a small set of common shapes that can be read off from the sequence. The third loop on the heavy chain, called CDR-H3, is different. It is long, varies widely between antibodies, and can take almost any shape. It usually sits at the centre of the binding site.

Getting the loop shapes right matters because they set how the antibody fits its target. Standard protein structure tools were built for stable folds and often place these loops wrongly. Knowledge-based methods that copy loops from known structures work well for the common shapes but struggle with CDR-H3.

The problem asks for a tool that takes an antibody sequence and returns three-dimensional models of its six loops, with a confidence estimate for each. It should be quick enough for large batches, and it should flag CDR-H3 predictions where the answer is uncertain.

## Why it matters

Antibody engineers and computational immunology groups need loop shapes to compare binding sites across many sequences. On day one, a team would model a batch of candidate antibodies and group them by the predicted shape of CDR-H3.

## The benchmark

Status: **needed**.

Reference structures are experimental antibody variable-region structures in the Protein Data Bank, with loops labelled by a standard numbering scheme. The loop library is built from structures deposited before a cut-off date. The final score uses antibodies deposited after the code is frozen, together with a blind set held by the benchmark keepers. The harness reports backbone RMSD per loop and the time per antibody on one 8-core CPU node.

## What exists today

Knowledge-based loop predictors and antibody-specific structure tools are open and fast, and they handle the short canonical loops well. CDR-H3 remains the hard case. Predicted loops are often close to a known shape but wrong in detail, and confidence estimates for CDR-H3 are poorly calibrated in many tools. Deep learning models trained on antibodies are improving but need careful blind testing.

## Where to start

Build a loop library from the Protein Data Bank, clustered by canonical class for the short loops. For CDR-H3, combine a fragment-based search with a short energy minimisation in a standard force field. Score candidates with a loop-only score. Calibrate confidence on a held-out loop set. Keep runtime low by caching fragment lookups.

## What counts

Full credit needs all three targets on the blind set. Partial credit goes to a tool that meets the short-loop target and reports calibrated uncertainty for CDR-H3, even if CDR-H3 accuracy misses its goal.
