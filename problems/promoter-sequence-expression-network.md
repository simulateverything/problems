---
id: promoter-sequence-expression-network
title: Neural network predicting gene expression from promoter DNA
short: A trained model that reads a stretch of DNA in front of a gene and predicts how strongly that gene will be expressed.
field: cells
tags:
- promoter
- deep-learning
- mpra
- gene-expression
- dna-sequence
difficulty: 52
benchmark: needed
status: open
reviewed: false
unlocks: Designers of gene therapies and synthetic circuits could screen thousands of promoter variants on a computer and send only the best candidates to the lab.
target:
- metric: Pearson correlation of predicted and measured expression on held-out promoter sequences from a massively parallel reporter assay
  goal: r ≥ 0.85
- metric: Mean absolute error in log expression on held-out sequences, compared with the best published sequence model on the same split
  goal: Lower than the published baseline
- metric: Time to score 10⁶ sequences, one H100 GPU
  goal: ≤ 10 min
compute: A few GPU-days for training on public reporter-assay data, and one GPU for scoring. Reference data are public and modest, so the main cost is model search.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A promoter is the stretch of DNA just before a gene that tells the cell how strongly to read it. Its sequence is packed with short motifs, spaced at particular distances, that attract transcription factors and the polymerase. Reading that code by eye is hard, and even small changes can shift expression several-fold. Designers of gene therapies and synthetic circuits need to know these effects before they order DNA.

Massively parallel reporter assays now measure the expression of many thousands of synthetic promoters in one experiment, and deep learning models trained on these data can predict expression from sequence. The difficulty is that predictions often fail on sequences that look different from the training set, and they rarely say which motifs drive the signal. Accuracy also varies between cell types.

The ask is a sequence model that predicts expression on held-out promoters with high correlation, beats the best published model on a fixed split, and scores a million sequences in minutes on one GPU. It should also report which motifs it relies on, so that biologists can check its reasoning against known binding sites.

## Why it matters

Gene therapy groups and synthetic biology labs would use it on day one. They could screen promoter variants for a target expression level in a chosen cell type, and rank candidates before any cloning or reporter work starts.

## The benchmark

Status: **needed**.

Reference data come from public massively parallel reporter assays in human cell lines, with each sequence measured in several replicates. Sequences are split by genomic region so that near-identical neighbours cannot appear in both training and test sets. A held-out set of new library designs, released after the model is frozen, is kept by the benchmark keepers. The harness reports correlation and error on that set, and wall time on one H100 GPU.

## What exists today

Several published deep learning models predict expression from promoter sequence, and some reach useful correlations on the assays they were trained on. Performance drops when the test sequences are designed differently, and cross-cell-type prediction is weaker. Attribution methods give motif-like maps, but these are not always reliable. The honest state is strong in-distribution prediction and weak transfer.

## Where to start

Begin with a public reporter-assay dataset and reproduce a published convolutional baseline on the same split. Then test how it fails on sequences from a different library design, and add augmentation or a held-out design to reduce that gap. Compare attribution maps against a known set of transcription factor motifs. Keep the final model small enough to score a million sequences in minutes.

## What counts

The target is met if held-out correlation is at least 0.85 and the model beats the published baseline on a fixed split within the timing target. Partial credit goes to a model that matches the baseline on in-distribution data and to a model that transfers well to a new library design.
