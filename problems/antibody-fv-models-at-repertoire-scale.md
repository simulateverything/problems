---
id: antibody-fv-models-at-repertoire-scale
title: Structure models for whole antibody repertoires on a cluster
short: A fast pipeline that builds three-dimensional models of the antibody variable regions in a large set of sequences.
field: biology
tags:
- antibody
- repertoire
- homology modelling
- pipeline
difficulty: 15
benchmark: needed
status: open
reviewed: false
unlocks: Immunology labs could model every antibody in a sequencing run and look for shared shapes, without waiting weeks.
target:
- metric: Median backbone RMSD of the Fv framework, against experimental antibody structures held out by date
  goal: ≤ 1.0 Å
- metric: Fraction of models with any CDR loop error above 4 Å, same held-out set
  goal: ≤ 15%
- metric: Throughput for one million antibody sequences, a 10-node cluster with 64 CPU cores per node
  goal: ≤ 72 h
compute: Building the template library and checking it needs a few CPU-days. The run itself is embarrassingly parallel.
starting_points:
- name: Protein Data Bank
  url: https://www.rcsb.org
  note: Template source for antibody framework and loop modelling.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Antibody sequencing now produces millions of antibody sequences from a single sample. Each sequence is a candidate binder, and each one has a three-dimensional shape that decides how it might bind. Modelling them one by one with a full structure predictor is too slow and too costly for that many sequences.

Antibody variable regions share a common frame, and their loops vary. Homology modelling, which copies the frame from a template and rebuilds the loops, is fast enough for large sets. Its weak point is the long CDR-H3 loop, where the copied shape can be far from the real one. Many pipelines do not report how wrong their models are, and that matters when the models are used to group sequences.

The problem asks for an open pipeline that takes a large set of antibody sequences and returns Fv models with a per-model estimate of loop reliability. It should run on a cluster, scale to millions of sequences, and flag the models that should not be trusted.

## Why it matters

Immunology and vaccine groups use repertoire models to find antibodies with similar shapes across donors and time points. On day one, a team would model a sequencing run and cluster the results by predicted binding-site shape.

## The benchmark

Status: **needed**.

Reference structures are experimental Fv structures from the Protein Data Bank, split by deposition date. The pipeline is frozen before the held-out structures are added to the template library, and the final score uses a blind set held by the benchmark keepers. The harness measures framework RMSD, the fraction of models with large loop errors, and throughput on a 10-node cluster with 64 CPU cores per node. The throughput test uses a fixed sample of antibody sequences of the stated size.

## What exists today

Open antibody homology modelling tools run quickly on single sequences, and some have been used for repertoire-scale work. Their CDR-H3 models are often inaccurate, and most do not give a reliability estimate per model. Full structure predictors are more accurate for individual antibodies but cost far more per sequence. Few open pipelines are built for large sets with per-model reliability.

## Where to start

Start from an existing homology modeller and parallelise it across sequences with a batch scheduler. Add a template selection step tuned to germline family. Estimate loop reliability from template agreement and sequence features. Calibrate on the held-out set. Keep memory use low so jobs fit on modest nodes.

## What counts

Full credit needs the framework, loop-error and throughput targets on the blind set. Partial credit goes to a pipeline that meets the framework target and reports loop reliability that is correct on most of the models it flags.
