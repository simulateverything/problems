---
id: shape-restrained-rna-modelling
title: RNA models that match chemical probing data at scale
short: A method that builds RNA shapes that agree with chemical probing experiments, which show which parts of the RNA are flexible.
field: biology
tags:
- rna
- chemical probing
- shape
- structure modelling
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Labs could turn a cheap chemical probing experiment into a three-dimensional model of their RNA, without a full structure study.
target:
- metric: Agreement between the model's flexibility profile and measured SHAPE reactivities, held-out RNAs, correlation
  goal: Pearson r ≥ 0.7
- metric: Base-pair F1 score against the known structure of held-out RNAs with probing data
  goal: ≥ 0.75
- metric: Wall time for a 500-nucleotide RNA with probing data, one 16-core CPU node
  goal: ≤ 1 h
compute: Calibrating the method needs a few hundred CPU-hours on public probing datasets. Each new RNA takes an hour.
starting_points:
- name: ViennaRNA
  url: https://github.com/ViennaRNA/ViennaRNA
  note: Open folding package whose energy model can take probing data as restraints.
- name: RNAcentral
  url: https://rnacentral.org
  note: Public RNA sequence collection, with links to some probing and structure data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Chemical probing is a cheap way to see the shape of an RNA. A reagent reacts with flexible bases and leaves a mark that can be read out by sequencing or gel analysis. The result is a list of numbers, one per base, that says which parts are flexible and which are held in place. It shows the shape only indirectly.

Turning that list into a model is not simple. The reactivities are noisy, depend on the experimental conditions, and do not map one-to-one onto base pairs. Modelling tools that use the data as restraints can improve the base-pair prediction, but they often over-fit the data, or they are too slow to run on many RNAs.

The problem asks for a method that takes an RNA sequence and its probing reactivities, and returns a shape model that agrees with the data and with the physics of folding. It should be able to report the uncertainty of the model, and it should not make the answer look more certain than the data allow.

## Why it matters

RNA biology labs use probing to study how a regulatory RNA changes shape in the cell. On day one, a lab would run probing on a wild-type and a mutant RNA and compare the two models to see which region has changed shape.

## The benchmark

Status: **needed**.

Reference data are public chemical probing datasets with known reference structures for the same RNAs, drawn from published probing studies. RNAs are held out by family, and a blind set of recent probing experiments, held back by the benchmark keepers, gives the final score. The harness reports the correlation with measured reactivities, base-pair F1, and runtime on one 16-core CPU node.

## What exists today

Folding tools can use probing data as soft restraints, and several improve base-pair accuracy on well-studied RNAs. The gain is smaller on RNAs with few known structures, and models often fit the data while missing the real shape. Few tools report uncertainty for each region, and the link between probing data and three-dimensional shape is still weak.

## Where to start

Use a folding energy model with probing-based pseudo-energies, and tune the scale of the restraint on a training set of RNAs. Sample an ensemble rather than one structure, and report the spread of base pairs. Check the flexibility profile against held-out probing data. Test whether the restraint helps on families not used for tuning.

## What counts

Full credit needs the correlation, base-pair and runtime targets on the blind set. Partial credit goes to a method that meets the correlation target and reports uncertainty honestly, even if the base-pair target is missed.
