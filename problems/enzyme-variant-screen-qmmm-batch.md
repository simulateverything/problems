---
id: enzyme-variant-screen-qmmm-batch
title: Batch QM/MM screening of enzyme variants on a small cluster
short: A pipeline that runs the same QM/MM reaction check across many enzyme variants, and returns a ranked list of barriers.
field: biology
tags:
- qm/mm
- batch screening
- enzymes
- workflow
difficulty: 27
benchmark: needed
status: open
reviewed: false
unlocks: Enzyme engineering teams could test a whole mutant library against a reaction model each week, instead of a handful of mutants a month.
target:
- metric: Rank agreement of barriers across 200 mutants, against a manual full QM/MM study on a held-out set
  goal: Spearman ρ ≥ 0.8
- metric: Throughput of completed reaction checks for 200 enzyme variants, one 64-core CPU node plus one H100 GPU
  goal: ≤ 7 days
- metric: Fraction of variants that finish without manual intervention
  goal: ≥ 95%
compute: Building the pipeline needs a few CPU-weeks of testing. The screen itself runs on a single modest cluster for about a week.
starting_points:
- name: CP2K
  url: https://www.cp2k.org
  note: Open code with QM/MM that can be run from scripts for many variants.
- name: AmberTools
  url: https://ambermd.org
  note: Open biomolecular tools for building variant structures.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Enzyme engineers often want to know how a mutation changes the chemistry of a reaction, not only how it binds. A QM/MM check on each variant gives that answer, but doing it by hand for a library of hundreds of variants is too slow, and the results are hard to compare when each run is set up differently.

The main hurdles are practical. Each variant needs its own setup, its own reactive-core check and its own path search, and some runs fail in ways that need a human to look at them. Ranking variants also needs the same settings everywhere, so that a small difference is not an artefact of the setup. Few open pipelines run this kind of check at scale with a clear record of failures.

The problem asks for a pipeline that takes a library of enzyme variants and a reaction, runs one standard QM/MM check on each, and returns a ranked list of barriers with a record of every failure. It should run unattended on a small cluster and keep the settings identical across variants.

## Why it matters

Enzyme engineering and drug design teams use these screens to prioritise mutants for experimental testing. On day one, a team would submit a mutant library and receive a ranked list of barriers, plus the variants that need a closer look.

## The benchmark

Status: **needed**.

Reference rankings come from full QM/MM studies on a held-out set of enzyme variants, run by hand with the same settings as the pipeline. Variants are held out by enzyme family and by mutation type, and a blind set generated after the pipeline is frozen gives the final score. The harness reports rank agreement, throughput on one 64-core CPU node with one H100 GPU, and the share of variants that finish without help.

## What exists today

Workflow managers and scripted QM/MM setups exist, and some groups run variant screens with them. Most published screens use a small number of variants, and failure handling is often done by hand. Open tools for full reaction checks across large libraries are not yet standard.

## Where to start

Use a workflow manager to queue one standard setup, path search and barrier check per variant. Add retry rules for common failures, and log every choice. Run a small pilot on a known mutant set to check rank agreement before the full library. Store all outputs in a fixed format, so rankings can be reproduced.

## What counts

Full credit needs all three targets on the blind set. Partial credit goes to a pipeline that meets the rank target and finishes at least 80% of variants unattended, with the failures listed.
