---
id: backmapping-melt-to-atomistic
title: Backmapping tool that rebuilds atomic polymer melts from bead models
short: A tool that takes a coarse bead model of a polymer melt and rebuilds every atom, so chemical detail can be studied again.
field: soft-matter
tags:
- backmapping
- coarse-graining
- polymer melt
- atomistic
- multiscale
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Coarse runs could be used for slow chain dynamics, then zoomed back to atoms to study local chemistry, such as how a crack forms in a plastic.
target:
- metric: Atomistic density and torsion-angle distributions after rebuilding, against a reference atomistic melt of the same chemistry
  goal: ≤ 2 % density difference and ≤ 5 % distribution overlap error
- metric: Overlap-free atom placement and energy after relaxation, against the reference force field
  goal: No close contacts below 0.9 Å, energy within 1 % of reference
- metric: Wall time to rebuild a melt of 10⁶ atoms, one 64-core CPU node
  goal: ≤ 10 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: A rebuild of a million atoms should take minutes on a CPU node. Validation needs reference atomistic melts, which take days of GPU time each to produce.
starting_points:
- name: GROMACS
  url: https://www.gromacs.org
  note: Standard atomistic engine for relaxing rebuilt melts.
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Its minimisation and dynamics tools can finish the relaxation step.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Backmapping goes the other way from coarse-graining. It starts from a bead model and puts the atoms back. A coarse model can run much longer, so it shows slow chain motion that atomistic runs cannot reach. Backmapping then turns a snapshot of that motion back into a full atomic melt, so chemical detail can be studied.

The problem is that many atomic arrangements fit one bead model. Placing atoms with simple geometry gives overlaps and strained bonds. Relaxing them can take hours, and a poor relaxation changes the chain shape the coarse model was meant to keep.

The task is a backmapping tool that rebuilds atomic detail quickly and gives a melt that looks and behaves like a real atomistic melt. It must avoid overlaps, keep chain shape, and match the density and local torsion statistics of a reference.

## Why it matters

Materials scientists use backmapped melts to study how a plastic fails at the atom level, starting from a slow coarse run. On day one, a fast rebuild lets them check a coarse result at atomic detail in an afternoon.

## The benchmark

Status: **needed**.

The reference is a set of atomistic melts generated with a public force field, each paired with its coarse model. The held-out part is a set of chain lengths and densities the developers do not see during tuning. The harness measures density, torsion distributions, close contacts and energy after relaxation, and the rebuild time on one 64-core CPU node.

## What exists today

Several published backmapping schemes work for specific polymers, and some are packaged in open tools. They are typically tuned to one chemistry and often need long manual relaxation. A general, fast tool that is validated across chemistries and checked on torsion statistics is not yet standard.

## Where to start

Start with one polymer family and a bead model made from a known atomistic melt. Place atoms along each bead's chain path, using fragment libraries of local geometry. Remove overlaps with a short soft-potential minimisation, then relax with the full force field. Compare density and torsion distributions with the reference. Then add more chemistries and automate the fragment choice.

## What counts

A tool meets the target if it passes the density, distribution, contact and wall-time lines together. Partial credit goes to a tool that gives overlap-free melts for one polymer family, even if torsion statistics are off.
