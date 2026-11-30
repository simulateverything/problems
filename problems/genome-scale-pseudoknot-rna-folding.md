---
id: genome-scale-pseudoknot-rna-folding
title: Folding long viral RNAs with pseudoknots, on a single node
short: A fast method that predicts the base pairs of long RNAs, including the knotted pairs that standard tools miss.
field: biology
tags:
- rna folding
- pseudoknots
- viral rna
- secondary structure
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Virologists could map the folded structure of a whole viral genome in an hour, and look for conserved structures to target.
target:
- metric: Base-pair F1 score on held-out RNA families that contain pseudoknots, against curated reference structures
  goal: ≥ 0.7
- metric: Base-pair F1 score on held-out families without pseudoknots, same references
  goal: ≥ 0.8
- metric: Wall time for a 30,000-nucleotide genome, one 16-core CPU node
  goal: ≤ 30 min
compute: Building the scoring model needs a few hundred CPU-hours on curated structures. A single genome runs in under an hour.
starting_points:
- name: ViennaRNA
  url: https://github.com/ViennaRNA/ViennaRNA
  note: Open folding package with an energy model that a pseudoknot extension can build on.
- name: Rfam
  url: https://rfam.org
  note: Curated RNA families with alignments and known structures, for splits and labels.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many RNAs fold into shapes defined by which bases pair with which. Most folding tools only allow pairs that nest neatly, like brackets. Some RNAs, including many viral ones, have pseudoknots, where the pairs cross over each other. Those crossed pairs are often functional, and they are the ones the standard tools leave out.

Allowing crossed pairs makes the search much harder. Exact methods are slow for long sequences, and heuristic methods can miss the right answer. Energy models for pseudoknots are also less well measured than for simple folds, so a method can look good on one family and fail on another.

The problem asks for a folding method that takes a long RNA sequence, such as a viral genome, and returns its base pairs, including pseudoknots, in a time that fits one computer node. The method should not lose accuracy on the ordinary structures that standard tools already get right.

## Why it matters

Virology and antiviral drug groups look for conserved structures in viral genomes, since those are often the parts that cannot mutate away. On day one, a team would fold a new viral genome and list the structured regions that are conserved across strains.

## The benchmark

Status: **needed**.

Reference structures come from curated pseudoknot and non-pseudoknot families in Rfam and from published structure databases, with base pairs taken from the reference structure. Families are held out so that no close relative is in training. A blind set of recently solved RNAs, held by the benchmark keepers, gives the final score. The harness reports base-pair F1 on each class of RNA, and runtime on a 16-core CPU node.

## What exists today

Standard folding packages predict nested structures quickly and well for most RNAs. Several methods extend them to pseudoknots, usually at a much higher cost or with a smaller energy model. Accuracy for pseudoknots is markedly lower, and the gap between families is large. Few tools are tested on whole long genomes.

## Where to start

Extend a nested-structure energy model with a small set of crossing-pair terms, fitted on curated pseudoknot families. Use a sparse search that keeps only plausible crossing pairs, to keep runtime low. Evaluate on family-held-out sets, and check that nested-only families do not lose accuracy. Time a full genome on one node early.

## What counts

Full credit needs both F1 targets and the genome runtime on the blind set. Partial credit goes to a method that meets the nested-only target and improves pseudoknot F1 over the standard tools, even if the pseudoknot target is missed.
