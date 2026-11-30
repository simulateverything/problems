---
id: dna-groove-binder-sequence-preference
title: Predicting which DNA sequences a small groove binder prefers
short: A tool that predicts which DNA sequences a small molecule sitting in the groove of the double helix will bind most tightly.
field: biology
tags:
- dna
- groove binders
- sequence preference
- nucleic acids
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Medicinal chemists could design DNA-binding molecules that target a chosen sequence, and avoid ones that bind many similar sites.
target:
- metric: Rank correlation between predicted and measured binding preferences across DNA sequences, held-out binder families
  goal: Spearman ρ ≥ 0.6
- metric: Accuracy of the predicted preferred sequence at each four-base-pair site, against measured selectivity data
  goal: ≥ 80%
- metric: Time to score 10,000 DNA sequences for one binder, one 8-core CPU node
  goal: ≤ 30 min
compute: Building the model needs a few hundred CPU-hours of molecular simulations and public selectivity data. Scoring is quick.
starting_points:
- name: Protein Data Bank
  url: https://www.rcsb.org
  note: Source of DNA structures with bound small molecules in the groove.
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: Open GPU molecular dynamics code for generating and checking groove complexes.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some small molecules fit into the groove of the DNA double helix and bind there. The best ones prefer a particular sequence, and that preference is what makes them useful as tools or drugs. Choosing a molecule that binds one target site, and not thousands of similar ones, is the main design problem.

The sequence preference depends on small shape and charge differences in the groove, and on how the DNA bends to accommodate the molecule. Predicting that from the molecule's shape alone is hard, and simulations that capture it are slow. Measured selectivity data exist for only a few binders, so models are easy to over-fit.

The problem asks for a tool that takes a groove binder's structure and a set of DNA sequences, and returns a predicted binding preference for each site. It should rank sequences the way measurements do, and it should be checked on binders that were not in training.

## Why it matters

Drug discovery and chemical biology groups design these molecules to target specific DNA sites. On day one, a team would score its candidate binders against the sequence it wants to target, and drop any that also bind many off-target sites.

## The benchmark

Status: **needed**.

Reference preferences come from measured DNA selectivity data for groove binders in published studies, and from reference simulations of binder-DNA complexes. Binder families are held out, so the test binders are unlike training binders. A blind set of recent selectivity measurements, held by the benchmark keepers, gives the final score. The harness reports rank correlation, site-level accuracy, and runtime on one 8-core CPU node.

## What exists today

Simple rules based on shape and hydrogen bonding give useful trends for a few well-known binders. Molecular simulation can capture the groove response but is too slow for large sequence sets. Measured selectivity data cover only a small number of binders, and predictions for new binders are much less reliable than for the ones used in training.

## Where to start

Generate complexes for a diverse set of binders and DNA sites with a fast simulation protocol. Train a model on interaction features from the complexes and on measured selectivity data. Use binder-family splits throughout. Score sequences in batches, and report the top-ranked sites with an uncertainty for each.

## What counts

Full credit needs the rank, site-accuracy and runtime targets on the blind set. Partial credit goes to a model that meets the rank target on held-out binder families and reports its failures on new shapes.
