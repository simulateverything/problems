---
id: small-fold-design-self-consistency-checker
title: Open self-consistency checker for designed backbones
short: A tool that checks whether a designed protein backbone can be filled with a sequence that folds back into the same shape, and reports the result.
field: biology
tags:
- protein design
- self-consistency
- validation
- inverse folding
- structure prediction
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Design teams could run one agreed check on every backbone, so that results from different labs can be compared on equal terms.
target:
- metric: Agreement of the checker's pass/fail call with a reference protocol on 1,000 designed backbones of known outcome
  goal: ≥ 95% agreement
- metric: 'Reproducibility: spread of the checker''s RMSD across three repeated runs with fixed seeds, one H100 GPU'
  goal: ≤ 0.05 Å
- metric: Wall time for one 150-residue backbone, one H100 GPU, including inverse folding and structure prediction
  goal: ≤ 3 min
- metric: Licence
  goal: OSI-approved, builds from source, runs from a single command
compute: Engineering work for a few weeks. Testing needs a single GPU and a reference set of designed backbones.
starting_points:
- name: ProteinMPNN
  url: https://github.com/dauparas/ProteinMPNN
  note: A fast inverse folding model, the design step in a self-consistency check.
- name: ColabFold
  url: https://github.com/sokrypton/ColabFold
  note: A practical structure predictor, used for the refold step.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A common test for a designed protein is simple. Choose a sequence for the backbone, predict the structure of that sequence, and see whether the prediction matches the backbone. If it does, the design is self-consistent. Many labs run this test, but each uses slightly different settings, so their results cannot be compared.

The difficulty is in the details. The number of sequences tried, the random seeds, the predictor version and the cut-off for a pass all change the answer. A check that is too strict rejects good designs, and one that is too loose lets bad ones through.

The task is to write one open checker with fixed settings, and to show that it agrees with a reference protocol on a labelled set of designs. It should be reproducible and simple to run.

## Why it matters

Protein designers and the teams that review their work. They use it on day one to filter a batch of backbones, and to report results in a form that other teams can repeat.

## The benchmark

Status: **needed**.

Build a labelled set of designed backbones with known outcomes, drawn from published design work and from fresh designs whose structures are fixed before the checker is written. Compare pass and fail calls with the reference protocol. Repeat each run three times with fixed seeds and report the spread of the RMSD. Time one 150-residue backbone on one H100.

## What exists today

Self-consistency checks are part of many design papers, and inverse folding and structure prediction tools are open. The settings are usually written in a notebook or a script that is not packaged. A standard, documented checker that gives repeatable pass and fail calls across labs is not yet common.

## Where to start

Package the existing inverse folding and structure prediction steps into one script with fixed seeds and fixed model versions. Choose a pass threshold on a labelled calibration set, and freeze it before testing on the held-out designs. Run each backbone through the same sequence count, and keep the results in a table with the RMSD for each. Write a short guide that states exactly what the check does and does not prove.

## What counts

Meeting all targets earns full credit. Partial credit goes to a checker that meets the agreement target and reproducibility target, even if the timing target is missed.
