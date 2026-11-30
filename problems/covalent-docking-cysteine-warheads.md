---
id: covalent-docking-cysteine-warheads
title: Docking covalent drugs that form a bond with a protein cysteine
short: A docking tool for drugs that attach permanently to a protein, predicting both how the drug fits and where the new chemical bond forms.
field: biology
tags:
- covalent docking
- cysteine
- warhead
- docking
- reactive ligands
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Covalent inhibitors could be screened as readily as ordinary drugs, which would widen the set of targets that can be drugged.
target:
- metric: Pose RMSD within 2 Å of experimental covalent complexes, 150 held-out complexes with cysteine or serine adducts
  goal: ≥ 0.6 of complexes
- metric: Correct identification of the reacting residue, same set
  goal: ≥ 0.9 of complexes
- metric: Wall time per ligand, one H100 GPU, one pocket
  goal: ≤ 30 s
- metric: Licence
  goal: OSI-approved, builds from source
compute: Engineering work for a few months, plus a few GPU-days for tests.
starting_points:
- name: gnina
  url: https://github.com/gnina/gnina
  note: A docking tool with a scoring function that a covalent extension could build on.
- name: RDKit
  url: https://github.com/rdkit/rdkit
  note: Handles chemical bonds and reaction templates for the warhead.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A covalent drug forms a permanent bond with its protein, often with a cysteine residue. The bond can give much longer action, but it also means the drug's shape must suit the bond-forming step as well as the pocket. Ordinary docking tools ignore the bond, so their poses are often wrong for covalent drugs.

The problem has two parts. The tool must decide which residue reacts and where the bond forms, and then find the pose that fits after the bond. Reactive groups are many, and the geometry of each one shapes the answer.

The task is to build an open covalent docking tool that handles common warheads and reacting residues, and that finds the experimental covalent pose on held-out complexes.

## Why it matters

Medicinal chemists designing covalent inhibitors for kinases and other cysteine-containing targets. They use it on day one to see whether a new warhead can reach the target residue, and in what pose, before they make the compound.

## The benchmark

Status: **needed**.

Use experimental covalent complexes from the structure database, and hold out a set that was not used to tune the warhead rules. Count a pose as correct when its heavy atoms are within 2 Å of the experimental pose after the bond is formed. Report the success rate and the reacting-residue accuracy, and time one ligand on one H100.

## What exists today

Covalent docking is supported in some commercial and academic tools, and it handles common warheads well. Open tools with broad warhead coverage, and with published accuracy on held-out complexes, are fewer. Many pipelines fix the reacting residue by hand, which removes one of the hardest decisions.

## Where to start

List the warhead types and reacting residues in the held-out complexes, and start with the most common. Model the bond formation with a template and then dock the bound ligand with the bond fixed. Compare the reacting-residue choice against experiment before tuning the pose search. Report results by warhead type, so the strengths and gaps are visible.

## What counts

Meeting all targets earns full credit. Partial credit goes to a tool that meets the pose target on the common warhead types, even if the reacting-residue target is missed.
