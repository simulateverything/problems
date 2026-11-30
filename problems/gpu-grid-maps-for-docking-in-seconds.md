---
id: gpu-grid-maps-for-docking-in-seconds
title: Receptor grid maps for docking, built in seconds on a GPU
short: A fast way to pre-compute the energy maps of a protein pocket that a docking program reads, so that setup takes seconds rather than minutes.
field: biology
tags:
- docking
- grid maps
- gpu
- pocket
- scoring
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Pockets could be prepared on the fly for many targets at once, which helps when a screen runs against a set of protein structures.
target:
- metric: Grid values vs the reference grid generator, same pocket and atom types, 200 held-out pockets, maximum absolute difference
  goal: ≤ 0.01 kcal/mol at grid points inside 10 Å of the pocket
- metric: Wall time for a 30 Å box with 0.375 Å spacing and 12 atom types, one H100 GPU
  goal: ≤ 5 s
- metric: Licence
  goal: OSI-approved, builds from source
compute: Engineering work for a few weeks. Testing needs one GPU and a reference grid generator.
starting_points:
- name: AutoDock-Vina
  url: https://github.com/ccsb-scripps/AutoDock-Vina
  note: A widely used docking program whose grid format is a common target for a port.
- name: gnina
  url: https://github.com/gnina/gnina
  note: A docking tool that builds on the same scoring ideas and uses GPUs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Docking programs score a ligand by looking up its energy in a set of grid maps, one per atom type, built around the protein pocket. Building these maps takes a noticeable time for each new structure, and a screen against many structures pays that cost each time.

The maps are simple in principle, since each grid point holds a sum of pairwise terms. The difficulty is matching the reference exactly, including cut-offs, smoothing and the treatment of buried and solvent-exposed atoms. A small mismatch shifts every score in the screen.

The task is to write a GPU grid generator that gives the same maps as the reference on held-out pockets, and that is fast enough that setup is no longer a bottleneck.

## Why it matters

Structure-based drug groups that dock against many protein structures or many pockets. They use it on day one to prepare a screen against a set of structures without waiting on the setup step.

## The benchmark

Status: **needed**.

Use pockets from experimental structures and hold out a set that was not used during development. The reference grid generator is run on the same inputs, and grid values are compared at each point inside 10 Å of the pocket. The test set is fixed before the GPU code is frozen. Time one 30 Å box on one H100 and report the median over all pockets.

## What exists today

Grid generation is built into several docking programs, and it is fast on a CPU for a single pocket. Its speed matters most for large screens over many structures, where the setup cost adds up. GPU versions exist in some research codes, but a standalone, documented grid generator that matches a reference exactly is less common.

## Where to start

Read the reference code to fix the exact cut-off and smoothing rules, then write the GPU kernel one atom type at a time. Test each atom type against the reference on a single pocket before combining them. Check the boundary of the box, where small indexing mistakes are common. Package the output in the same file format as the reference, so that it is a drop-in replacement.

## What counts

Meeting all targets earns full credit. Partial credit goes to a generator that meets the agreement target on all test pockets, even if the timing target is missed.
