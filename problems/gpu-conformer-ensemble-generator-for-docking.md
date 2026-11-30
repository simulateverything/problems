---
id: gpu-conformer-ensemble-generator-for-docking
title: Diverse 3D ligand shapes for docking, generated fast on a GPU
short: A fast generator of many different three-dimensional shapes for a small molecule, to feed into a docking program.
field: biology
tags:
- conformers
- docking
- gpu
- ligand shape
- cheminformatics
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Large docking screens could prepare ligand shapes in the same pass as the library, so that the shape set is no longer a separate project.
target:
- metric: Fraction of reference low-energy conformers covered within 0.5 Å heavy-atom RMSD, 500 held-out drug-like molecules, vs a reference conformer generator
  goal: ≥ 0.95 of the reference coverage
- metric: Time to generate 50 conformers for one molecule, one H100 GPU, batch of 1,000 molecules
  goal: ≤ 0.02 s per molecule
- metric: Licence
  goal: OSI-approved, builds from source
compute: Engineering work for a few weeks. Testing needs one GPU and a reference conformer set.
starting_points:
- name: RDKit
  url: https://github.com/rdkit/rdkit
  note: Includes a reference conformer generator, the comparison point for coverage.
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: GPU energy and minimisation routines that a conformer search can reuse.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most docking programs need a three-dimensional shape for each ligand, and a small molecule can take many shapes. A docking run that uses only one shape can miss the one that fits the pocket. Generating a set of shapes that covers the important ones is therefore part of docking.

The difficulty is breadth without waste. A generator that makes many shapes that are all alike is cheap but misses the rare ones, and a generator that tries every torsion is slow. The shapes must also be physically reasonable, with no clashes inside the molecule.

The task is to write a GPU conformer generator that covers the low-energy shapes of drug-like molecules as well as a reference generator, in a fraction of the time, when many molecules are processed together.

## Why it matters

Virtual screening teams who dock large libraries and need shapes for each molecule before the docking run. They use it on day one to prepare a library in a few hours instead of days.

## The benchmark

Status: **needed**.

Use drug-like molecules with known low-energy shapes from experimental and high-level reference data, and hold out a set that was not used in development. Compare the coverage of reference shapes by the generator's output, using heavy-atom RMSD after alignment. Time the generation of 50 conformers per molecule for a batch of 1,000 molecules on one H100.

## What exists today

Rule-based and stochastic conformer generators are standard in cheminformatics, and they are accurate for drug-like molecules. They run on CPUs and take noticeable time for large libraries. GPU conformer generators exist in recent research, but an open tool with documented coverage on a held-out set is less common.

## Where to start

Measure the reference generator's coverage on a held-out set, and find the molecules where it is weakest. Build a GPU search that perturbs torsions in batches and keeps a diverse set of minima. Use the coverage measure to set the number of conformers, not a fixed rule. Check the output for clashes, and report the molecules that still fail coverage.

## What counts

Meeting all targets earns full credit. Partial credit goes to a generator that meets the coverage target and runs in at most 0.1 s per molecule on the same GPU.
