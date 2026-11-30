---
id: utr-translation-initiation-predictor
title: Predictor of translation start rate from 5′ untranslated sequence
short: A model that reads the start of an mRNA's untranslated region and predicts how readily ribosomes begin making protein from it.
field: cells
tags:
- translation-initiation
- utr
- ribosome
- mrna
- prediction
difficulty: 47
benchmark: needed
status: open
reviewed: false
unlocks: Vaccine and mRNA-therapy designers could choose untranslated regions that give a target protein level before building a construct.
target:
- metric: Correlation of predicted and measured mean ribosome load on held-out 5′ UTR sequences from a massively parallel reporter assay
  goal: r ≥ 0.8
- metric: Time to score 10⁶ UTR sequences, one H100 GPU
  goal: ≤ 5 min
- metric: Accuracy of predicted start codon use compared with a biochemical reference on held-out transcripts
  goal: ≥ 90% agreement
compute: A few GPU-days for training on public reporter data and one GPU for scoring. Reference assays are public.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Before a ribosome can make protein from an mRNA, it must find and begin at a start codon. The sequence in front of that codon, the 5′ untranslated region, helps or hinders this step. Some sequences recruit ribosomes strongly, others weakly, and the difference can change protein output many times over. This matters for vaccines and mRNA medicines, where the untranslated regions set the dose of protein a patient receives.

How the sequence works is only partly understood. Structure, upstream start codons and the spacing between motifs all play a part. Reporter experiments can now measure the translation of thousands of designed sequences at once, but the models built on them often fail on sequences far from their training data.

The ask is a predictor that gives the mean ribosome load of a 5′ untranslated region with high correlation on held-out designs, scores a million sequences in minutes on one GPU, and agrees with biochemical measurements of which start codon is used on held-out transcripts.

## Why it matters

Designers of mRNA vaccines and therapies would use it on day one to pick untranslated regions that give a target protein level. Academic labs studying translation would use it to propose sequence changes for testing.

## The benchmark

Status: **needed**.

Reference data come from public massively parallel translation reporter assays, with sequences split by design library so that related designs stay in the same set. A blind library, designed and measured after the model is frozen, is kept by the benchmark keepers. Start codon use is checked against published ribosome profiling calls on held-out transcripts. The harness reports correlation, start codon agreement and timing on one H100 GPU.

## What exists today

Published deep learning models predict mean ribosome load from 5′ untranslated sequence with useful accuracy on the library they were trained on. Start codon choice is harder to predict, and models often miss upstream open reading frames. Transfer to new cell types and to designs with very different composition is limited. The honest state is good in-library prediction and modest out-of-library accuracy.

## Where to start

Reproduce a published reporter-trained convolutional model on a public library and record its errors by sequence class. Add features for upstream start codons and predicted local structure, and test whether they reduce errors on held-out designs. Use the ribosome profiling calls as a second target for start codon choice. Keep inference light enough to score a million sequences in minutes.

## What counts

The target is met if held-out correlation is at least 0.8, start codon agreement is at least 90%, and scoring runs within the time target. Partial credit goes to a model that wins on in-library data and to one that improves start codon prediction alone.
