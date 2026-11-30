---
id: g-quadruplex-topology-prediction
title: Predicting the fold of G-quadruplex DNA and RNA from sequence
short: A tool that predicts which fold a G-rich DNA or RNA sequence takes when it forms a G-quadruplex, a four-stranded structure.
field: biology
tags:
- g-quadruplex
- dna
- rna
- topology
- sequence
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could find likely G-quadruplex sites in a genome and predict their fold, which tells them which ones a drug could stabilise.
target:
- metric: Fraction of held-out G-quadruplex sequences where the predicted strand orientation and loop topology match the measured fold
  goal: ≥ 85%
- metric: Fraction of held-out sequences where the predicted quadruplex is correct among the top three candidates
  goal: ≥ 95%
- metric: Time to scan a 10-megabase sequence, one 8-core CPU node
  goal: ≤ 30 min
compute: Building the classifier needs a few CPU-hours on labelled sequences. Scanning a genome is quick.
starting_points:
- name: Protein Data Bank
  url: https://www.rcsb.org
  note: Source of solved G-quadruplex structures for labels.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

G-quadruplexes are four-stranded shapes that some G-rich stretches of DNA and RNA adopt. They stack flat layers of guanine bases and can form in telomeres, promoters and untranslated regions. They are of interest as drug targets, because small molecules that stabilise them can change how a gene is read.

A G-rich sequence can fold in several ways. The strands can run in the same or opposite directions, and the loops that join them can take many shapes. Which fold forms depends on the loop lengths, the surrounding bases and the ions in the solution. Most sequence scanners find candidate sites but do not predict the fold.

The problem asks for a tool that takes a G-rich sequence and its context, and predicts the likely quadruplex fold and the stacking pattern, with a score for each candidate. The tool should be fast enough for genome scans, and it should say which folds it cannot tell apart.

## Why it matters

Chemical biology and drug discovery groups use quadruplex maps to pick sites where a stabiliser might act. On day one, a team would scan a set of promoters, see which sites are likely to fold, and pick the ones to test with a binder.

## The benchmark

Status: **needed**.

Reference folds come from solved G-quadruplex structures in the Protein Data Bank and from measured folding data for short G-rich sequences in published studies. Sequences are held out by family and loop pattern. A blind set of recently measured sequences, held by the benchmark keepers, gives the final score. The harness reports topology accuracy, top-three accuracy, and scan time on one 8-core CPU node.

## What exists today

Motif scanners find G-rich candidates quickly, and rule-based tools predict some folds. Those tools often report a single fold without a confidence measure, and they are less accurate when the loops are unusual. Ion conditions are rarely modelled, which limits agreement with measured folds.

## Where to start

Label sequences with the fold type from solved and measured structures, then train a classifier on loop lengths, base context and strand patterns. Add an ion-condition input from the measurement set. Use family-level splits, and report the top three folds with scores. Scan a genome to check speed early.

## What counts

Full credit needs the topology, top-three and scan-time targets on the blind set. Partial credit goes to a classifier that meets the topology target on DNA and reports results for RNA separately.
