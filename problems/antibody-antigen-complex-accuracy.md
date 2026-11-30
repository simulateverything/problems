---
id: antibody-antigen-complex-accuracy
title: Antibody-antigen complex structures, accurate at the binding loop
short: An open tool that predicts how an antibody sits on its target protein, with the key binding loop placed correctly.
field: biology
tags:
- antibody
- antigen
- complex prediction
- structure
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Antibody engineers could see where a new antibody binds before any lab work, and choose which variants to make.
target:
- metric: DockQ score on antibody-antigen complexes released after the code is frozen, against experimental structures
  goal: ≥ 0.23 on at least 70% of cases
- metric: CDR-H3 loop backbone RMSD on the same blind set, against experimental structures
  goal: ≤ 2.0 Å on at least 50% of cases
- metric: Wall time per complex, sequences up to 400 residues in total, one H100 GPU
  goal: ≤ 10 min
compute: Training a complex predictor needs thousands of GPU-hours. A single prediction should take minutes on one GPU.
starting_points:
- name: AlphaFold
  url: https://github.com/google-deepmind/alphafold
  note: Open code that includes multi-chain complex prediction, a base for antibody work.
- name: Protein Data Bank
  url: https://www.rcsb.org
  note: Source of experimental antibody-antigen structures.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Antibodies are the immune system's targeting proteins. Each one binds a specific shape on another protein, called the antigen, and drugs and diagnostics often copy that trick. Knowing exactly how an antibody sits on its antigen tells designers which spots to change to make it tighter or more selective.

The hard part is the CDR-H3 loop, a flexible stretch of about 10 to 20 residues that varies most between antibodies and makes most of the contact. General protein complex predictors often place it wrongly, and a wrong placement gives a wrong picture of the interface. Antibody-specific tools do better on the loop, but they are still not reliable enough to trust without checking.

The problem asks for an open predictor that takes an antibody sequence and an antigen structure or sequence, and returns a complex model with the binding loop placed correctly. It should be honest about its own confidence, so a user knows which predictions to believe.

## Why it matters

Antibody discovery and antibody drug teams use these models to decide which residues to mutate and which patch of the target to aim at. On day one, a team would rank candidate antibodies by how plausibly they bind the intended patch, and flag designs whose predicted loops clash with the target surface.

## The benchmark

Status: **needed**.

Reference data are experimental antibody-antigen complexes from the Protein Data Bank, sorted by deposition date. Models are frozen before a cut-off date, then scored on complexes deposited afterwards, so the code cannot have seen the answers. Scoring uses DockQ against the experimental structure, plus CDR-H3 backbone RMSD. A blind set of recent complexes, held back by the benchmark keepers, gives the final score. Reference hardware is one H100 GPU, and the harness reports wall time and failure rates alongside accuracy.

## What exists today

Several open predictors handle antibody-antigen pairs, including multimer versions of AlphaFold and ColabFold-style pipelines, and some antibody-tuned models. They get the overall interface right in a useful share of cases. The CDR-H3 loop remains the weak point, and accuracy drops for antigens with few related structures in the training data. Confidence scores can overstate how well the loop is placed.

## Where to start

Start from an open complex predictor and fine-tune it on antibody-antigen structures, with the CDR-H3 loop weighted in the loss. Try a dedicated loop-sampling step that generates many loop conformations and ranks them with an interface score. Compare against plain predictors on a fixed held-out list. Measure how often the top-ranked model is correct, not only whether some model in a large pool is correct.

## What counts

Full credit requires the accuracy targets on the blind set, with the speed target met on the stated hardware. Partial credit goes to a predictor that beats plain multimer models on CDR-H3 placement, even if it misses the overall interface target.
