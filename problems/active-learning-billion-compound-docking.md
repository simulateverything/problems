---
id: active-learning-billion-compound-docking
title: Top docking scores from a billion compounds, few docking calls
short: A method that docks only a small part of a huge library, learns from those results, and finds most of the best-scoring molecules without docking all of them.
field: biology
tags:
- virtual screening
- active learning
- docking
- large libraries
- surrogate model
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Ultra-large libraries could be searched on a normal cluster budget, so that more chemical space is covered before a project chooses what to make.
target:
- metric: Fraction of the true top 0.1% docking scores found, 1 billion-compound library, compared with exhaustive docking on a 10-million subset
  goal: ≥ 0.7
- metric: Fraction of the library docked, same library
  goal: ≤ 5%
- metric: Wall time for the full search, 1,000 H100 GPUs
  goal: ≤ 72 h
- metric: Top-100 hit rate vs experimental activity on a held-out assay, same library
  goal: ≥ 2× the random hit rate
compute: Docking a few percent of a billion compounds costs thousands of GPU-hours per target. Development needs a few hundred GPU-hours per target.
starting_points:
- name: AutoDock-Vina
  url: https://github.com/ccsb-scripps/AutoDock-Vina
  note: A docking program that can serve as the scoring step.
- name: gnina
  url: https://github.com/gnina/gnina
  note: A docking and scoring tool with GPU support, used in screening pipelines.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Virtual screening ranks a library by docking each molecule into a pocket. Libraries now reach billions of compounds, and docking every one is out of reach for most groups. A search that docks a small part of the library, learns which chemistry scores well, and then chooses what to dock next could cover far more chemistry for the same cost.

The difficulty is that the learned model must be reliable on molecules it has not seen. A model that is confident and wrong sends the search to the wrong part of the library. The choice of the next batch, the size of the first sample and the stopping rule all affect the answer.

The task is to build an open active-learning docking pipeline that finds most of the best molecules in a billion-compound library after docking only a few percent of it.

## Why it matters

Drug discovery groups that search very large make-on-demand libraries for a new target. They use it on day one to choose which molecules to buy, make or assay, from a search that covers far more of the library than a plain docking run.

## The benchmark

Status: **needed**.

Use a large library with docking scores from exhaustive docking on a 10-million-compound subset as the reference, and hold out the targets used for tuning. Run the active-learning search on the full library and count how many of the reference top 0.1% are found. Check the top hits against held-out experimental activity for one target, and time the full search on 1,000 H100 GPUs.

## What exists today

Active-learning and surrogate-model screening have been published, and they reduce the number of docking calls by large factors in some studies. Their results depend on the target and the library, and reported recall numbers are hard to compare. Open pipelines that are documented, and that report recall against exhaustive docking, are fewer than the published method papers.

## Where to start

Start with a small random sample of the library, dock it, and train a simple model on fingerprints of the molecules and their scores. Choose the next batch by a mix of predicted score and uncertainty, and repeat for a fixed number of rounds. Keep the stopping rule fixed before the test. Measure recall against the exhaustive reference on a subset, and check that the model does not overfit to one chemotype.

## What counts

Meeting all targets earns full credit. Partial credit goes to a pipeline that meets the recall target while docking at most 10% of the library, even if the cost target is missed.
