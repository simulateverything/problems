---
id: proteome-scale-structure-prediction-node
title: Predict every protein in a proteome on one GPU node
short: A pipeline that predicts the 3D shape of every protein in a whole organism's genome overnight, on a single computer with several graphics cards.
field: biology
tags:
- proteome
- structure prediction
- high throughput
- gpu
- pipeline
difficulty: 33
benchmark: needed
status: open
reviewed: false
unlocks: Each new genome could get a complete structural atlas as soon as it is sequenced, so that comparative studies start from shapes rather than from guesses.
target:
- metric: TM-score vs experimental structures, 300 held-out proteins from the same proteome, compared with a full-accuracy reference run
  goal: ≥ 0.95 of the reference median
- metric: Wall time for one 20,000-protein proteome of mixed lengths, one node with 8 H100 GPUs
  goal: ≤ 24 h
- metric: Fraction of proteins that complete without a crash or time-out, same node and set
  goal: ≥ 0.99
- metric: Cost of the run, one node with 8 H100 GPUs
  goal: ≤ 300 GPU-hours
compute: A few hundred GPU-hours per proteome for a full run. Developing the pipeline needs a single node for several weeks.
starting_points:
- name: ColabFold
  url: https://github.com/sokrypton/ColabFold
  note: A practical batch pipeline for many sequences, a good starting point for orchestration.
- name: OpenFold
  url: https://github.com/aqlaboratory/openfold
  note: An open reimplementation that makes it easier to tune memory use and batching.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A typical genome encodes thousands of proteins. Predicting the shape of each one used to be a project in itself. Now the predictors are fast enough to run a whole proteome, but a naive run takes days and fails on the longest sequences.

The hard part is engineering. Proteins vary from about 50 to several thousand residues, and memory use grows fast with length. A good pipeline must sort work, batch short chains, split long ones, recover from failures and keep the output consistent, all without losing accuracy.

The task is to build an open pipeline that predicts every protein in a standard proteome on one GPU node in a day. It should match a slower reference run on the accuracy measure, and it should finish nearly every protein.

## Why it matters

Comparative genomics groups, structural annotation projects and teams that screen whole organisms for drug targets. They use it on day one to get a structure for every gene in a new genome, then search that set for families and pockets.

## The benchmark

Status: **needed**.

Choose a proteome with many experimentally solved structures, such as a model organism, and hold out 300 proteins from the structure-based evaluation. Run a slow, full-accuracy reference configuration once, then the pipeline on the same set. Report TM-score agreement with the reference and with experiment, the completion rate, and the wall time and GPU-hours on one eight-GPU H100 node.

## What exists today

Batch tools for predicting many structures exist, and organisations have published whole-proteome databases built with them. These runs took large compute budgets and were often done by teams with dedicated infrastructure. Open pipelines that run a full proteome on one node, with documented failure handling and reproducible settings, are fewer and vary in quality.

## Where to start

Profile the predictor on a range of lengths, and fit a memory model that predicts peak use for each chain. Sort chains into bins with similar cost, and use a scheduler that keeps all GPUs busy. Decide ahead of time how to handle the longest chains, such as splitting domains or running them at reduced depth. Build a checkpoint file so that a crash resumes where it stopped, and log every failure by reason.

## What counts

Meeting all targets earns full credit. Partial credit goes to a pipeline that completes at least 0.99 of proteins and meets the time target at a lower accuracy agreement of 0.90 of the reference median.
