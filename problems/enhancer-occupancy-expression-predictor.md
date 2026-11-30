---
id: enhancer-occupancy-expression-predictor
title: Enhancer-level model predicting gene expression across cell types
short: A model that predicts how strongly a gene is expressed in a given cell type, from the DNA of its enhancers and how open that DNA is.
field: cells
tags:
- enhancer
- transcription-factor
- chromatin-accessibility
- gene-expression
- cell-type
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: Developmental biologists could predict how an enhancer deletion changes gene output in each tissue, and prioritise which noncoding variants to test in the lab.
target:
- metric: Correlation of predicted and measured expression across held-out genes and cell types, from single-cell RNA sequencing
  goal: r ≥ 0.7
- metric: Accuracy of predicted expression change after an enhancer deletion, compared with a CRISPR deletion dataset on held-out loci, mean absolute error in log₂ units
  goal: ≤ 0.5
- metric: Time to predict expression for all human genes across 50 cell types, one H100 GPU
  goal: ≤ 30 min
compute: Several hundred GPU-days for training on public single-cell and accessibility data, and one GPU for prediction. Reference data are public, including CRISPR perturbation sets.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A gene is switched on by enhancers, stretches of DNA that can sit far away and loop to the gene. Which enhancers are active depends on the cell type, the transcription factors present and how open the chromatin is. A variant in a noncoding enhancer can change expression of a gene in one tissue and leave other tissues alone. Most disease-linked variants in the genome sit in these regions.

Predicting this from DNA alone is far harder than predicting from promoter sequence. The same motif may act in one cell type and be silent in another, and enhancer-gene links are poorly known. Models trained on single-cell data and accessibility maps show promise, but they struggle to predict the effect of a deletion they have not seen.

The ask is a model that predicts expression across genes and cell types, matches CRISPR deletion effects on held-out loci, and runs across all human genes in 50 cell types in half an hour on one GPU.

## Why it matters

Developmental biologists and clinical geneticists studying noncoding variants would use it on day one. They could choose which enhancer deletions to test, and predict the tissues a variant is most likely to affect.

## The benchmark

Status: **needed**.

Reference data come from public single-cell RNA sequencing, chromatin accessibility maps and CRISPR enhancer deletion screens in human cell types. Loci are split by chromosome, and a set of deletions from a later screen, released after the model is frozen, is kept by the benchmark keepers. The harness reports correlation across cell types, deletion error and wall time on one H100 GPU.

## What exists today

Deep learning models that predict expression from sequence and accessibility have been published, and some capture cell-type differences well. Predicting the effect of a deletion at a specific enhancer is much less reliable, and enhancer-gene links remain uncertain. Performance on unseen cell types is weaker than on training ones. The honest state is useful for cell-type trends and rough for individual enhancer effects.

## Where to start

Begin by reproducing a published sequence and accessibility model on one tissue, and measure its error on held-out genes. Add the CRISPR deletion data as a separate target to check enhancer-level effects. Test transfer to a cell type left out of training. Keep the enhancer-gene link model simple at first, based on distance and contact data, and then test whether a learned link helps.

## What counts

The target is met if held-out correlation is at least 0.7, deletion error is at most 0.5 log₂ units and the full prediction runs within the time target. Partial credit goes to a model that predicts cell-type trends well and to one that beats a distance-only baseline on deletion effects.
