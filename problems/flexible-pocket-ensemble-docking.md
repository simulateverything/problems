---
id: flexible-pocket-ensemble-docking
title: Docking into proteins whose pocket shape changes on binding
short: A docking method that accounts for a protein pocket that moves when a ligand arrives, so that poses fit the induced shape rather than the first structure.
field: biology
tags:
- induced fit
- docking
- protein flexibility
- ensemble docking
- pocket
difficulty: 82
benchmark: needed
status: open
reviewed: false
unlocks: Docking would stop failing on targets where the pocket reshapes around the drug, which covers many of the most useful kinase and receptor targets.
target:
- metric: Pose RMSD within 2 Å of experimental complexes, 150 held-out complexes with large pocket rearrangement
  goal: ≥ 0.6 of complexes
- metric: Side-chain and loop placement RMSD vs experimental complexes, same set
  goal: ≤ 1.5 Å for pocket residues
- metric: Wall time per ligand, one H100 GPU, with the pocket ensemble precomputed
  goal: ≤ 10 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: Generating pocket ensembles costs hundreds of GPU-hours per target. Docking with the ensemble costs minutes per ligand.
starting_points:
- name: gnina
  url: https://github.com/gnina/gnina
  note: A docking program with flexible-residue support to build on.
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: GPU molecular dynamics for generating pocket conformations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most docking runs treat the protein as rigid, or allow only a few side chains to move. Yet many pockets change shape when a ligand binds, with side chains and loops rearranging to fit it. A pose that fits the first structure may then be wrong, and a pose that would fit the final shape may be missed.

The difficulty is the size of the search. Allowing many pocket atoms to move makes the search space huge, and the scoring must still rank poses reliably. Pocket ensembles help, but the number of shapes needed to cover the true one is not known in advance.

The task is to build an open docking method that uses a pocket ensemble, or a flexible pocket model, and that finds experimental poses for held-out complexes with large pocket rearrangements.

## Why it matters

Drug discovery teams on targets with large pocket changes, such as kinases with flexible activation loops. They use it on day one to see whether a ligand's pose agrees with a plausible induced shape, rather than with a single crystal structure.

## The benchmark

Status: **needed**.

Use complexes with large pocket rearrangements that have both an apo structure and a bound structure, and hold out a set that was not used in development. Generate the pocket ensemble without the bound structure. Count a pose as correct when its heavy atoms are within 2 Å of the experimental pose. Report the success rate and pocket placement error, and time one ligand on one H100.

## What exists today

Ensemble docking and flexible side-chain docking are available in some tools, and they improve on rigid docking for many targets. Large loop rearrangements are still hard, and the success rate drops sharply for them. Open tools that report success on held-out complexes with large pocket changes are fewer.

## Where to start

Start with a rigid docking baseline on the held-out set and sort the failures by how much the pocket moved. Add side-chain flexibility first, then generate a small pocket ensemble with short simulations. Score poses in each pocket shape and report the best. Keep the bound structure entirely out of the ensemble generation, so that the test is fair.

## What counts

Meeting all targets earns full credit. Partial credit goes to a method that meets the pose target on held-out complexes with side-chain rearrangement only, even if the loop target is missed.
