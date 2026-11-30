---
id: nascent-pausing-genome-simulator
title: Genome-wide RNA polymerase traffic simulator with pausing
short: A simulator of RNA polymerase moving along every gene, including the pauses that slow it, to predict where it piles up.
field: cells
tags:
- rna-polymerase
- pausing
- transcription
- genome-wide
- simulation
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could predict how a pausing-factor drug or a promoter mutation shifts polymerase density along genes, and check this against nascent transcription maps before any experiment.
target:
- metric: Correlation of predicted and measured polymerase density along held-out genes, from nascent transcription sequencing
  goal: r ≥ 0.75
- metric: Wall time to simulate polymerase traffic on all human protein-coding genes for one cell type, one H100 GPU
  goal: ≤ 6 hours
- metric: Predicted change in pause position after a pausing-factor perturbation, compared with a measured shift on held-out genes, mean absolute error in kilobases
  goal: ≤ 0.5 kb
compute: One H100 GPU for simulation, and several GPU-days for calibration. Public nascent sequencing and perturbation data supply the reference.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

RNA polymerase is the molecular machine that copies a gene into RNA. It does not run at a steady pace. It pauses at certain sites, often just after the start of a gene, and these pauses shape how much RNA is made and how polymerase is spread along the gene. Pausing is a key control point for many genes, and drugs that act on pausing factors change the pattern at many sites at once.

The difficulty is that polymerase traffic involves many machines on the same gene, each one blocking the next. Simulating this across the genome means handling millions of positions and many polymerases per gene. Current models describe a few genes well, but are slow to run across all of them and hard to calibrate with perturbation data.

The ask is a genome-wide simulator that predicts polymerase density along held-out genes, runs across all human protein-coding genes in one cell type within six hours on one GPU, and reproduces the shift in pause position after a pausing-factor perturbation.

## Why it matters

Transcription biologists and drug developers working on pausing factors would use it on day one. They could predict which genes respond to a pausing-factor drug and where the pattern should change, and choose experiments accordingly.

## The benchmark

Status: **needed**.

Reference data come from public nascent transcription sequencing in human cell lines, with and without pausing-factor perturbation. Genes are split by chromosome, and perturbation data from a later study, released after the code is frozen, is held back by the benchmark keepers. The harness reports correlation of density profiles, the pause shift error and wall time on one H100 GPU.

## What exists today

Single-gene models of polymerase traffic exist, and a few genome-wide simulators have been published for yeast and for human genes at coarse resolution. They reproduce broad density patterns but miss fine pause positions. Calibration against perturbation data is rarely done at genome scale. The honest state is good for coarse patterns and weak for exact pause sites.

## Where to start

Begin with a single-gene polymerase traffic model using a totally asymmetric exclusion process on one gene with well-known pausing. Check it against nascent sequencing on held-out genes. Then scale to many genes on one GPU, sharing a pool of free polymerase, and calibrate pausing rates on a training split. Test pause shifts only after the baseline density match is within target.

## What counts

The target is met if held-out density correlation is at least 0.75, the genome-wide run finishes within six hours on one H100, and the pause shift error is within 0.5 kb. Partial credit goes to a single-gene model that matches density profiles and to a genome-wide run that matches coarse patterns.
