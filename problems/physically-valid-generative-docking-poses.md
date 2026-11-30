---
id: physically-valid-generative-docking-poses
title: Docking poses from a generative model that are physically valid
short: A learned model that proposes where a drug sits in a pocket, with checks that reject poses with clashes or impossible geometry.
field: biology
tags:
- docking
- generative model
- pose prediction
- diffusion
- physical validity
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Pose predictions could be made quickly for many ligands, with the checks giving users a reason to trust or reject each one.
target:
- metric: Pose RMSD within 2 Å of experimental complexes, 300 held-out protein-ligand complexes released after the training cutoff
  goal: ≥ 0.7 of complexes
- metric: Fraction of submitted poses that pass the physical checks (no severe clashes, valid bond lengths and angles, correct stereochemistry)
  goal: ≥ 0.98
- metric: Wall time per ligand, one H100 GPU, 40 poses
  goal: ≤ 10 s
- metric: Licence
  goal: OSI-approved, weights and code public
compute: Training on public complexes needs a few hundred GPU-days. Inference is seconds per ligand on one GPU.
starting_points:
- name: DiffDock
  url: https://github.com/gcorso/DiffDock
  note: An open generative docking model, a base for pose proposals and checks.
- name: RDKit
  url: https://github.com/rdkit/rdkit
  note: Geometry and stereochemistry checks for generated ligands.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Recent learned models can propose a ligand pose in one pass, which is much faster than a search. They are less reliable at the physical details, though. Some poses have atoms on top of one another, bonds of impossible length, or stereochemistry that the molecule cannot have. These poses can look fine on a score but would be useless to a chemist.

The challenge is to keep the speed of the learned model and remove the invalid poses without rejecting the good ones. A strict check that throws away many correct poses is as unhelpful as no check at all.

The task is to build an open generative docking tool with physical validity checks, and to show that it finds experimental poses on held-out complexes while nearly every pose it returns is physically valid.

## Why it matters

Medicinal chemists and structural biologists who dock many ligands and need a plausible pose for each one. They use it on day one to see where a ligand sits in a pocket and whether the pose is good enough to plan a modification.

## The benchmark

Status: **needed**.

Use held-out protein-ligand complexes released after the model's training cutoff, so no test complex was seen in training. Measure the RMSD of the top pose against the experimental pose, and run the physical checks on all returned poses. Report the success rate, the valid-pose fraction and the time per ligand on one H100.

## What exists today

Generative docking models have shown good pose accuracy on some benchmarks, and they are much faster than search-based docking. Their outputs often contain physically implausible poses, and published results do not always report validity. Open tools that combine a learned pose model with documented checks, and that report both accuracy and validity on held-out complexes, are less common.

## Where to start

Run an open generative docking model on a held-out set and measure both accuracy and validity separately. Add the checks one at a time, and measure how many correct poses each check removes. Use a light physical refinement step to fix small clashes rather than discarding the pose. Report the pass rate for each check, so that the cost of the checks is visible.

## What counts

Meeting all targets earns full credit. Partial credit goes to a model that meets the accuracy target and the validity target together on held-out complexes, even if the timing target is missed.
