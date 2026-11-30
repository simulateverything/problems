---
id: laptop-single-sequence-fold-predictor
title: Protein shape from one sequence, in seconds on a laptop
short: A fast predictor that gives a protein's 3D shape from its amino acid letters alone, with no search through related sequences.
field: biology
tags:
- protein structure
- structure prediction
- language model
- fast inference
- cpu
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Any biologist with a laptop could get a usable shape for a new protein while reading a paper, without queuing for a cluster or waiting for a sequence database search.
target:
- metric: TM-score vs experimental structures, held-out proteins released after the training cutoff, single-sequence input
  goal: ≥ 0.70 median
- metric: Wall time for one 300-residue protein, one 8-core laptop CPU, no GPU
  goal: ≤ 60 s
- metric: Peak memory for one 300-residue protein, one 8-core laptop CPU
  goal: ≤ 8 GB
- metric: Licence
  goal: OSI-approved licence, weights and code both public
compute: Training a protein language model and a structure head needs a few hundred GPU-days. Inference for a single chain should need only a laptop.
starting_points:
- name: ESMFold
  url: https://github.com/facebookresearch/esm
  note: A single-sequence structure predictor built on a protein language model; a reference point for speed and accuracy.
- name: ColabFold
  url: https://github.com/sokrypton/ColabFold
  note: Practical packaging of fast structure predictors, useful for comparing outputs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Protein structure prediction is now routine when a protein has many known relatives. Many proteins have few, though, and the usual route then needs a slow search through sequence databases. A predictor that reads one sequence and returns a shape would skip that step.

The hard part is accuracy. A model trained on sequences alone must learn enough about how amino acids pack together to reach the quality of the best tools, which lean on evolutionary information. Doing this in a small model that runs on a laptop CPU is the open question.

The task is to build an open predictor that takes one sequence and returns a 3D model with a confidence estimate. It should be accurate on proteins it has not seen, and it should run on ordinary hardware in about a minute per chain.

## Why it matters

Structural biologists, teachers and graduate students who need a quick model of a new protein. They use it on day one to decide whether a protein is worth a deeper study, to plan a mutation, or to check a construct before ordering DNA.

## The benchmark

Status: **needed**.

Use experimentally solved structures from the Protein Data Bank that were released after the training cutoff of the model, so no test protein was seen in training. Only the single sequence is given as input. Score each predicted model against the experimental structure with TM-score, and report the median and the spread across the held-out set. Time and memory are measured on a fixed laptop-class CPU with no GPU.

## What exists today

Single-sequence predictors based on large protein language models exist and run quickly on a GPU. Their accuracy is good for well-represented folds and falls off for proteins unlike their training data. On a CPU they are slower, and the tools with the best accuracy still use multiple sequence alignments, which take time to build. A CPU-only, single-sequence tool that matches them on fresh proteins is not yet established.

## Where to start

Begin with a published single-sequence language model and add a structure head that is light enough for CPU inference. Distil the outputs of a larger, slower predictor into the small model, then check the distilled model on held-out proteins. Quantise the weights and profile the attention layers, which usually dominate the cost. Keep an honest log of which fold classes fail, since that tells you where to spend extra training data.

## What counts

Meeting every target earns full credit. Partial credit goes to a predictor that meets the accuracy target on a GPU alone, or that meets the CPU time target at a TM-score of 0.6 or more.
