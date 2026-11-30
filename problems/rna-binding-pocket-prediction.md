---
id: rna-binding-pocket-prediction
title: Finding pockets in RNA that small molecules could bind
short: A tool that marks the spots on an RNA shape where a small drug-like molecule could fit and stick.
field: biology
tags:
- rna
- binding pockets
- small molecules
- drug targets
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Drug teams could pick RNA targets on a computer, by listing the pockets that are most likely to hold a binder.
target:
- metric: Fraction of known small-molecule binding sites in held-out RNA structures that are ranked in the top three predicted pockets
  goal: ≥ 70%
- metric: Average number of predicted pockets per RNA with no known binder, held-out RNAs
  goal: ≤ 5
- metric: Wall time for a 200-nucleotide RNA structure, one 8-core CPU node
  goal: ≤ 2 min
compute: Building the pocket model needs a few hundred CPU-hours on RNA-ligand structures. Each prediction runs in minutes.
starting_points:
- name: Protein Data Bank
  url: https://www.rcsb.org
  note: Source of RNA structures with bound small molecules.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most drugs work by fitting into a pocket on a protein. RNA is also a drug target, for example in infection and in some inherited diseases, but its surface is different. It is more charged, more open, and more flexible, so pockets are harder to spot and harder to judge.

Pocket finders built for proteins often produce many false pockets on RNA, or miss the cavities that small molecules actually use. Only a few hundred RNA structures with bound small molecules exist, so learning a pocket model from them is hard. Even a correct pocket can be unhelpful if it is too shallow or too exposed.

The problem asks for a tool that takes an RNA structure, possibly predicted, and returns its likely small-molecule pockets, ranked. Each pocket should come with a score and a note on its depth and openness. The tool should be honest about how many pockets are false.

## Why it matters

Teams working on RNA-targeting drugs need a short list of pockets before they run any screen. On day one, a team would run the tool on a disease-linked RNA and choose the top pockets for a binding assay.

## The benchmark

Status: **needed**.

Reference pockets come from experimental RNA structures with bound small molecules in the Protein Data Bank. Structures are split by RNA family, so test RNAs are unlike training RNAs. A blind set of recent RNA-ligand structures, held back by the benchmark keepers, gives the final score. The harness reports the top-three hit rate, the false pocket count per RNA, and runtime on one 8-core CPU node.

## What exists today

General pocket finders are open and fast, and they work well on proteins. On RNA they tend to report many pockets, most of which do not bind small molecules. A few tools have been adapted for RNA, but they are tested on small sets of structures. Pocket predictions from predicted rather than measured RNA shapes are much less reliable.

## Where to start

Compute geometric and electrostatic features for candidate cavities on the RNA surface, and train a ranking model on the known binding sites. Add a depth and openness score. Evaluate with family-level splits. Test on predicted RNA shapes as a second check, and report how the ranking changes.

## What counts

Full credit needs the top-three hit rate and false pocket count on the blind set, with runtime on one node. Partial credit goes to a pocket finder that meets the hit-rate target on experimental structures and reports its performance on predicted shapes.
