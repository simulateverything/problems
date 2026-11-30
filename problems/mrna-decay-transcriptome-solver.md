---
id: mrna-decay-transcriptome-solver
title: Transcriptome-wide mRNA decay solver
short: A solver that estimates how long each messenger RNA survives in a cell, and how that changes when a gene is perturbed.
field: cells
tags:
- mrna-decay
- half-life
- transcriptome
- rna-stability
- ode
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Labs could estimate the mRNA half-life of every gene from a single time course, and predict which transcripts will fall after a drug or knockdown.
target:
- metric: Correlation of predicted and measured mRNA half-lives on held-out genes, from a metabolic labelling dataset
  goal: r ≥ 0.7
- metric: Time to fit decay rates for 20,000 human genes from a 6-point time course, one 16-core CPU node
  goal: ≤ 30 min
- metric: Predicted fold change after transcription inhibition, compared with measured fold change on held-out genes, mean absolute error in log₂ units
  goal: ≤ 0.3
compute: A 16-core CPU node for fitting. Calibration uses public metabolic labelling and transcription inhibition time courses.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Each messenger RNA is made, used and then broken down. Its half-life, the time for half the molecules to disappear, can differ many-fold between genes. Decay rates shape how fast a cell changes its output, and they explain why some transcripts respond to a signal at once while others lag. Many disease-linked changes in gene output come from changes in decay, not in making.

Measuring half-lives needs labelling or inhibition experiments, and each dataset covers a limited set of conditions. Decay also depends on sequence features, such as the length of the 3′ untranslated region and the presence of binding sites for decay factors, and these effects vary between cell types.

The ask is a solver that fits decay rates for all human genes from a short time course, predicts half-lives on held-out genes, and gives the right fold change after transcription is inhibited. It should run on the whole transcriptome in half an hour on one CPU node.

## Why it matters

Molecular biologists studying gene regulation would use it on day one to pick the right time points for a knockdown study. Drug discovery teams would use it to see which transcripts a compound is likely to change.

## The benchmark

Status: **needed**.

Reference data come from public metabolic labelling and transcription inhibition time courses in human cell lines. Genes are split at random with a fixed seed into calibration and held-out sets, and a blind set from a later dataset is kept by the benchmark keepers. The harness reports correlation, fold change error and fitting time on one 16-core CPU node.

## What exists today

Half-life datasets are public for several human cell lines, and simple exponential decay fitting is standard in many packages. Sequence-based predictors exist and capture some of the trends. Transfer across cell types is limited, and fitting from a short time course with few points is noisy. The honest state is reasonable ranking of genes within a dataset and weaker transfer.

## Where to start

Fit a single exponential decay model to one public labelling dataset and measure its agreement with a second dataset from the same cell line. Add a shared prior across genes with similar 3′ UTR length, and test whether it reduces error on held-out genes. Model the transcription inhibition response as a separate decay process, and check the fold change predictions before scaling to the whole transcriptome.

## What counts

The target is met if held-out correlation is at least 0.7 and the whole-transcriptome fit runs within 30 minutes on one 16-core node. Partial credit goes to a per-gene fit that matches public half-lives and to a fold change predictor that beats a constant-decay baseline.
