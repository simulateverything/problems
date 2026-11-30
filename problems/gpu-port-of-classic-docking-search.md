---
id: gpu-port-of-classic-docking-search
title: A GPU port of a classic docking search that matches its poses
short: A graphics-card version of a well-known docking search, giving the same poses and scores as the original but many times faster.
field: biology
tags:
- docking
- gpu
- pose search
- port
- monte carlo
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: A docking run could fit on a single GPU for a whole pocket, instead of waiting in a queue of CPU cores.
target:
- metric: Best pose RMSD vs the reference program's best pose, 300 held-out protein-ligand complexes, same scoring function
  goal: ≤ 1.0 Å for at least 90% of complexes
- metric: Docking score difference vs the reference program, same poses, same inputs
  goal: ≤ 0.2 kcal/mol, median
- metric: Wall time per ligand, one H100 GPU, one pocket
  goal: ≤ 1 s
- metric: Licence
  goal: OSI-approved, builds from source
compute: Engineering work for a few weeks. Testing needs a GPU and the reference program.
starting_points:
- name: AutoDock-Vina
  url: https://github.com/ccsb-scripps/AutoDock-Vina
  note: A reference docking program with a clear, open search and scoring design.
- name: gnina
  url: https://github.com/gnina/gnina
  note: A docking program with GPU support to compare against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Docking programs search for the pose of a ligand in a pocket, then score each pose. A classic search is accurate and was designed for CPUs. Running it on a graphics card would let one device dock many ligands at once, but the search is full of small decisions that must match the original.

The challenge is faithfulness. A port that is faster but finds different poses is not useful as a replacement, and differences in random number handling or rounding can make results diverge. The port must also keep the same scoring function, so that scores can be compared.

The task is to write a GPU version of a well-known docking search, with the same scoring function, that finds poses matching the reference on held-out complexes and runs in about a second per ligand on one GPU.

## Why it matters

Structure-based drug teams who dock many ligands to one pocket. They use it on day one to run a set of ligands on a single workstation GPU rather than a cluster of CPU cores.

## The benchmark

Status: **needed**.

Use protein-ligand complexes with experimental structures, and hold out a set that was not used during development. Run the reference program and the port with the same inputs, scoring function and search settings, and compare the best pose and score. Time one ligand on one H100 and report the median.

## What exists today

The reference docking programs are open and widely used, and they run on CPUs. GPU docking tools exist, and some use different search and scoring methods. A GPU version that reproduces a specific reference's poses and scores closely is less common, and this makes it hard to tell whether speed has cost accuracy.

## Where to start

Begin with the reference program's search loop and identify its random-number usage and its scoring terms. Port the scoring function first and check each term against the reference on fixed poses. Then port the search, and compare the poses on the held-out set after each change. Keep a log of any deviations and explain them.

## What counts

Meeting all targets earns full credit. Partial credit goes to a port that meets the pose target on held-out complexes, even if the speed target is missed.
