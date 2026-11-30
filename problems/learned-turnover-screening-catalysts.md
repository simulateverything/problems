---
id: learned-turnover-screening-catalysts
title: Screening catalyst designs with a learned model of turnover
short: Ranks candidate catalysts by how fast they should turn over, using a model trained on measured reaction rates and calculated descriptors.
field: chemistry
tags:
- catalyst-screening
- turnover
- descriptors
- machine-learning
- homogeneous-catalysis
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Catalyst designers could rank a library of hundreds of ligand designs in an afternoon, and send only the top ones to detailed study.
target:
- metric: Spearman rank correlation with measured turnover frequencies for held-out catalysts
  goal: ≥ 0.7
- metric: Mean absolute error of log10 turnover frequency vs measured values, held-out catalysts
  goal: ≤ 1 log unit
- metric: Time to rank 500 candidate catalysts from precomputed descriptors, one 8-core CPU node
  goal: ≤ 10 minutes
compute: Training needs descriptors for a set of catalysts with measured rates. Ranking uses precomputed descriptors and runs on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Turnover frequency measures how many reactions a catalyst completes per unit time. It decides whether a catalyst is useful. Measuring it for each candidate is slow, and calculating it from first principles needs detailed mechanistic work for each design.

Descriptor-based models use quantities that are cheap to compute, such as steric and electronic measures of the ligands, to predict rates. They are fast, but their accuracy depends on the chemical families covered by the training data.

The task is to build a learned screening model that ranks catalysts by turnover, with the rank accuracy stated on catalysts held out from training.

## Why it matters

Teams developing catalysts for pharmaceutical synthesis or fuel conversion would use it on day one to choose which ligand designs to make and test.

## The benchmark

Status: **needed**.

Reference data are measured turnover frequencies from published catalysis studies, with the conditions recorded. The benchmark keepers hold out catalysts from families absent in training. The harness reports rank correlation and the error on held-out catalysts, and the timing on the stated CPU node.

## What exists today

Descriptor-based screening is used in catalyst design, and open models exist for some reaction families. Their accuracy depends on the training families, and turnover depends on conditions that are often not recorded. Few open models are tested on held-out families.

## Where to start

Choose one reaction family with many measured turnover frequencies and consistent conditions. Compute a small set of steric and electronic descriptors for each catalyst. Fit a simple model and check its rank correlation on held-out catalysts. Then test on a second family. Record the conditions used in each measurement, and exclude records with missing conditions.

## What counts

Meets the target if the rank and error lines both hold on held-out catalysts, within the stated time. Partial credit goes to a model that ranks correctly within one reaction family, with the family named.
