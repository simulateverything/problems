---
id: peptide-and-macrocycle-docking-tool
title: Docking peptides and macrocycles with many flexible bonds
short: A docking method for large, floppy molecules such as peptides and macrocycles, which have too many shapes for ordinary docking to search.
field: biology
tags:
- peptides
- macrocycles
- docking
- flexible ligands
- conformational search
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Peptide and macrocycle drugs, which can reach targets that small molecules cannot, could be screened in silico with the same ease as small molecules.
target:
- metric: Pose RMSD within 2 Å of experimental complexes, 100 held-out peptide and macrocycle complexes, 5 to 15 residues or 30 to 60 heavy atoms
  goal: ≥ 0.5 of complexes
- metric: Fraction of docked poses with no ring or peptide-bond geometry errors, same set
  goal: ≥ 0.98
- metric: Wall time per molecule, one H100 GPU, one pocket
  goal: ≤ 10 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: Engineering work for several months, plus a few GPU-days for tests.
starting_points:
- name: AutoDock-Vina
  url: https://github.com/ccsb-scripps/AutoDock-Vina
  note: A docking program whose search could be extended to flexible torsions.
- name: RDKit
  url: https://github.com/rdkit/rdkit
  note: Handles ring and peptide geometry for the ligand model.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Peptides and macrocycles are large, flexible molecules. Their many rotatable bonds allow a huge number of shapes, and only a few suit a given pocket. Standard docking tools either fix most of the bonds or search too few shapes, so they often miss the right pose for these molecules.

The search is hard for two reasons. The number of torsions makes exhaustive search impossible, and rings and peptide bonds must keep their correct geometry while the molecule moves. Scoring must also tolerate the many conformations a floppy molecule can adopt.

The task is to build an open docking tool for peptides and macrocycles, which keeps the chemistry valid during the search and finds the experimental pose for held-out complexes in a reasonable time.

## Why it matters

Teams developing peptide and macrocycle drugs, and academic groups studying natural products. They use it on day one to see whether a candidate cyclic peptide can reach a binding site in a plausible shape, before they synthesise it.

## The benchmark

Status: **needed**.

Use experimental peptide and macrocycle complexes from the structure database, and hold out a set that was not used during development. Count a pose as correct when its heavy atoms are within 2 Å of the experimental pose. Report the success rate and the fraction of poses with valid geometry, and time one molecule on one H100.

## What exists today

Docking tools can handle some flexible peptides, but their success rate falls as the molecule grows and as the number of rotatable bonds rises. Specialised peptide docking methods exist and show better results for short peptides. Open tools that report success on held-out macrocycles of varied size are fewer.

## Where to start

Begin with a rigid-ring model and add torsion sampling for the open chain first. Enforce ring closure and peptide-bond geometry during the search, not only at the end. Benchmark by size class, from short peptides to larger macrocycles, and report the success rate for each. Use a set of starting conformers from a fast generator to seed the search.

## What counts

Meeting all targets earns full credit. Partial credit goes to a method that meets the pose target on short peptides only, if the size range is reported honestly.
