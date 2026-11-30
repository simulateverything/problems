---
id: splicing-isoform-kinetics-model
title: Splicing kinetics model for isoform-level gene output
short: A model of how fast introns are removed from each transcript, so the mix of mRNA isoforms a gene produces can be predicted.
field: cells
tags:
- splicing
- isoform
- rna-processing
- kinetics
- transcriptome
difficulty: 38
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could predict how a splice-site mutation shifts the isoform mix of a gene, and whether the shift changes protein output, before running the experiment.
target:
- metric: Correlation of predicted and measured isoform fractions on held-out genes, from long-read and short-read RNA sequencing
  goal: r ≥ 0.8
- metric: Time to fit splicing rates for 20,000 human genes, one 32-core CPU node
  goal: ≤ 2 hours
- metric: Predicted change in isoform fraction after a splice-site variant, compared with a minigene assay on held-out variants, mean absolute error
  goal: ≤ 0.1
compute: A 32-core CPU node for fitting, and a few hundred CPU hours for a full calibration. Public long-read and short-read datasets are used.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most human genes produce several versions of their mRNA, called isoforms, by joining different sets of exons. Each intron must be cut out of the pre-mRNA, and the speed of this cutting decides how much of each isoform is made. Changes in splicing speed can switch a gene from one protein to another, or send an mRNA to decay. Many disease variants act this way rather than by changing the protein itself.

Splicing is fast relative to transcription in many cases, but the sequence of events is hard to measure. Short-read sequencing gives counts of junctions but struggles to resolve full isoforms. Long-read sequencing resolves isoforms but in lower numbers. Kinetic models that link splicing speed to isoform fractions exist, but they are usually fitted gene by gene.

The ask is a tool that fits splicing rates across the transcriptome, predicts isoform fractions on held-out genes, and estimates the effect of a splice-site variant that matches a minigene assay. It should run on all human genes in a few hours on one CPU node.

## Why it matters

Clinical genetics groups interpreting splice-site variants would use it on day one to judge whether a variant shifts isoforms enough to matter. Transcriptomics labs would use it to model isoform changes in disease samples.

## The benchmark

Status: **needed**.

Reference data come from public long-read and short-read RNA sequencing of human cell lines, with isoform fractions set by long-read consensus where available. Genes are split by chromosome, and a set of minigene splicing assays from a later study, released after the model is frozen, is kept by the benchmark keepers as a blind test. The harness reports isoform correlation, the variant error and wall time on one 32-core CPU node.

## What exists today

Several isoform quantification tools and splicing kinetic models are open source. They estimate isoform fractions well for well-annotated genes and are less reliable for rare isoforms. Kinetic models for splicing speed are mostly fitted per gene, and predictions for splice-site variants are only rough. The honest state is good quantification and weak variant effect prediction.

## Where to start

Begin with an isoform quantification method on one public long-read dataset and measure its errors on well-annotated genes. Add a simple kinetic model for intron removal per gene, and check it against the held-out junction counts. Then fit the model across the transcriptome with a shared prior, and test a set of splice-site variants against minigene data before adding any new features.

## What counts

The target is met if held-out isoform correlation is at least 0.8 and the transcriptome fit finishes within two hours on one 32-core node. Partial credit goes to a per-gene kinetic model that matches junction counts and to a variant predictor that beats a fixed-effect baseline.
