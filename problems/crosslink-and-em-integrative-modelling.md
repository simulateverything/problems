---
id: crosslink-and-em-integrative-modelling
title: Complex models from crosslinking mass spectrometry and cryo-EM maps
short: A tool that builds a model of a protein complex by combining crosslinking mass spectrometry data with a low-resolution map.
field: biology
tags:
- integrative modelling
- crosslinking
- mass spectrometry
- cryo-em
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Labs studying large complexes, which are hard to crystallise, could get a model that fits both their map and their crosslinks, and see where the two disagree.
target:
- metric: Fraction of crosslinks satisfied by the model within the expected distance, held-out complexes with reference structures
  goal: ≥ 90%
- metric: Backbone RMSD of the best model to the reference structure of held-out complexes with known structures
  goal: ≤ 5 Å
- metric: Wall time for a complex of 2,000 residues, one 32-core CPU node
  goal: ≤ 12 h
compute: Validating the method needs a few hundred CPU-hours on public complexes. Each model then takes about half a day.
starting_points:
- name: IMP
  url: https://integrativemodeling.org
  note: Open Integrative Modeling Platform for combining experimental restraints into models.
- name: EMDB
  url: https://www.ebi.ac.uk/emdb
  note: Public archive of cryo-EM maps for complexes with known structures.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many protein complexes are too large or too flexible for one method to solve. Crosslinking mass spectrometry tells which parts of the complex sit close together, and a low-resolution cryo-EM map shows the overall envelope. Each gives a partial picture. Combined, they can give a model that neither could give alone.

The difficulty is that the data have different accuracy and different blind spots. Crosslinks can be false, and some regions are invisible to the map. Sampling the many ways to arrange the parts is slow, and a model that fits all the data can still be wrong in a region that the data do not cover.

The problem asks for a tool that takes crosslinking mass spectrometry data and a low-resolution map and returns models of the complex, with a score for each model and a report of conflicting data. It should be honest about which regions are well determined and which are not.

## Why it matters

Structural biology labs studying machinery such as ribosomes or transport complexes use these models to plan experiments and to design interface mutants. On day one, a team would build a model from its crosslinks and map, and pick two residues to mutate and test in a binding assay.

## The benchmark

Status: **needed**.

Reference complexes come from published structures in the wwPDB archive, with the crosslinks and maps for the same complexes from public archives such as EMDB. Complexes are held out by family, and a blind set of recent complexes, held back by the benchmark keepers, gives the final score. The harness reports crosslink satisfaction, RMSD to the reference, and wall time on one 32-core CPU node.

## What exists today

Integrative modelling platforms are open and have been used for many complexes. Their models are often good on the regions the data cover and loose elsewhere. Handling false crosslinks and map-model conflicts is manual in most studies, and few tools report a consistent confidence for each part of the model.

## Where to start

Set up the sampling with the open integrative modelling platform, using the map envelope and the crosslink distance restraints. Add a filter for likely false crosslinks, based on consistency with the map. Score models with a combined fit, and report the crosslinks the best model cannot satisfy. Validate on held-out complexes before any scale-up.

## What counts

Full credit needs the crosslink, RMSD and runtime targets on the blind set. Partial credit goes to a tool that meets the crosslink target and reports conflicts clearly, even if the RMSD target is missed.
