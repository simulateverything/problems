---
id: sequence-only-protein-pair-prediction
title: Telling which protein pairs bind from sequence alone
short: A tool that predicts whether two proteins bind each other, using only their amino acid sequences.
field: biology
tags:
- protein interactions
- sequence
- network
- language model
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Biologists could map likely interaction partners across a whole proteome in an afternoon, then test the best candidates in a lab.
target:
- metric: Precision at 30% recall on human protein pairs held out by discovery date, against experimental interaction data
  goal: ≥ 0.5
- metric: Precision at 30% recall on pairs from a species not used in training, against experimental interaction data
  goal: ≥ 0.3
- metric: Time to score all pairs among 20,000 human proteins, one H100 GPU
  goal: ≤ 6 h
compute: Training a pair model on top of protein language model embeddings needs hundreds of GPU-hours. Scoring is cheap once embeddings exist.
starting_points:
- name: ESM
  url: https://github.com/facebookresearch/esm
  note: Open protein language models that can supply sequence features.
- name: STRING
  url: https://string-db.org
  note: Large public network of known and predicted protein links, useful for labels.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Cells run on protein partners. Two proteins that bind each other usually work together, so knowing which pairs bind maps much of cell biology. Experiments find some pairs but cover only a small fraction of the possible combinations, and most of the rest will never be tested.

Predicting pairs from sequence is hard because binding depends on shape and surface chemistry, which sequence only hints at. Methods that combine language model embeddings with evolutionary signals do better than sequence similarity alone. The results are still noisy, and performance drops sharply when the test proteins are unlike anything in training.

The problem asks for a tool that scores every pair in a proteome from sequences only, and ranks the pairs so that the top of the list is mostly real. It should say when it cannot judge a pair, and it should hold up on pairs that are dissimilar from the training data.

## Why it matters

Systems biology groups and drug target teams use interaction maps to find protein complexes and possible off-target effects. On day one, a team would score its protein of interest against a proteome and pick the top candidates for a pull-down experiment.

## The benchmark

Status: **needed**.

Positive labels come from curated experimental interaction databases. Splits are made by discovery date, so test pairs were reported after the training cut-off, and by species, so the held-out organism contributes no proteins to training. Negative pairs are sampled to match the degree distribution of positives. Scoring uses precision at fixed recall on the held-out sets. A blind set of recent pairs, held by the benchmark keepers, gives the final score. Runtime is measured on one H100 GPU.

## What exists today

Open tools exist that combine language model embeddings with co-evolution signals, and older methods use sequence homology or known complexes. Under strict splits that hold out whole families or species, performance falls well below the headline numbers reported on random splits. Many tools also score well-studied proteins higher, which reflects how much data they have rather than real skill.

## Where to start

Train a cross-attention or siamese head on frozen protein language model embeddings. Add paired alignment features where they are available. Use hard negatives chosen by sequence similarity, and evaluate with family-level splits. Test calibration on rarely studied proteins. Keep the pair model simple enough that the all-pairs scoring step stays cheap.

## What counts

Full credit needs the human time-split target and the cross-species target, with the runtime target on one H100. Partial credit goes to a tool that clears the first target but not the second, with a published split protocol.
