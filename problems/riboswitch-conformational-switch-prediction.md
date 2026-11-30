---
id: riboswitch-conformational-switch-prediction
title: Telling which shape a riboswitch takes when it binds its ligand
short: A tool that predicts the two shapes a riboswitch RNA can take, with and without its ligand, and how easily it switches.
field: biology
tags:
- riboswitches
- rna switches
- ligand binding
- rna structure
difficulty: 78
benchmark: needed
status: open
reviewed: false
unlocks: Drug teams could target a riboswitch in the shape it takes when it is switched on or off, and see which mutations would change the switch.
target:
- metric: Correct assignment of the ligand-bound or ligand-free shape on held-out riboswitches, against experimental structures
  goal: ≥ 85% of cases
- metric: RMSD of the predicted bound and free shapes, against experimental structures for held-out riboswitches
  goal: ≤ 4 Å median
- metric: Wall time per riboswitch of 100 nucleotides, one H100 GPU
  goal: ≤ 6 h
compute: Development needs thousands of GPU-hours for sampling and training, plus curated riboswitch structures. A single assessment should take hours.
starting_points:
- name: Rfam
  url: https://rfam.org
  note: Curated RNA families, including the riboswitch families, with alignments.
- name: Protein Data Bank
  url: https://www.rcsb.org
  note: Source of experimental riboswitch structures in bound and free states.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A riboswitch is a piece of RNA that changes its shape when a small molecule binds to it. The shape change switches a gene on or off. Riboswitches are common in bacteria, and some are targets for new antibiotics, because they are absent from human cells and their ligand pockets are well defined.

Predicting which shape is which is hard. The two states differ by a few parts of the chain, and the ligand must be placed in the right pocket with the right contacts. Models trained on one state often miss the other. The free state is also flexible, so the most probable shape is not always the one that binds the ligand.

The problem asks for a tool that takes a riboswitch sequence and its ligand, and returns a model of the bound and free shapes, with a probability that the ligand switches the shape. It should flag cases where the switch is uncertain, and it should predict how mutations in the pocket would change the switch.

## Why it matters

Antibacterial teams and RNA biology groups use riboswitches as both drug targets and sensors. On day one, a team would model a riboswitch from a pathogen in both states and choose the pocket that differs most, to design a ligand that locks the off state.

## The benchmark

Status: **needed**.

Reference shapes come from experimental riboswitch structures in the Protein Data Bank, in bound and free states where both exist, with families taken from Rfam. Families are held out, so the test riboswitches are unlike the training set. A blind set of recent riboswitch structures, held back by the benchmark keepers, gives the final score. The harness reports state assignment accuracy, RMSD of each state, and runtime on one H100 GPU.

## What exists today

Structure prediction for individual RNAs is improving, and some tools model ligand-bound riboswitch pockets. Predicting both states from sequence, and the switch between them, is not yet reliable. Most studies model one state well and the other only roughly. Few tools are tested on held-out riboswitch families.

## Where to start

Combine a secondary-structure model of both states with a three-dimensional builder that places the ligand in a pocket. Use the family-level splits to tune the state classifier. Estimate the switch probability from the energy gap between states. Test pocket mutations on held-out families, and report the cases where the predicted state is wrong.

## What counts

Full credit needs the state assignment, RMSD and runtime targets on the blind set. Partial credit goes to a tool that meets the state assignment target on held-out families and reports calibrated switch probabilities.
