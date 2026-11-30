---
id: calibrated-uncertainty-for-crystal-models
title: Error bars on each atom of a crystal structure, checked against held-out data
short: A method that gives every atom in an X-ray model a calibrated error estimate, so that users know which atoms to trust.
field: biology
tags:
- x-ray crystallography
- uncertainty
- model quality
- refinement
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Users of crystal structures in drug design could see which parts of a binding site are well defined, and avoid building on the rest.
target:
- metric: Calibration of per-atom positional error against the error to a held-out, higher-quality structure of the same protein
  goal: within 20% of the true error on average
- metric: 'Coverage: fraction of atoms whose true position lies inside the reported 90% interval, held-out structures'
  goal: between 85% and 95%
- metric: Time to estimate errors for a 5,000-atom structure, one 8-core CPU node
  goal: ≤ 10 min
compute: Building the calibration needs a few CPU-days of refinement on paired structures from the archive. Each estimate then takes minutes.
starting_points:
- name: wwPDB
  url: https://www.wwpdb.org
  note: Archive of deposited crystal structures, including repeat structures for paired checks.
- name: Phenix
  url: https://phenix-online.org
  note: Open crystallography suite with refinement tools that report atom-level quality.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A crystal structure is a model, and parts of it are much more certain than others. A ligand's core may be clear, while its tail or a surface loop is smeared across the map. Refinement programs report one set of numbers per atom, but those numbers are not calibrated, so a high value does not reliably mean that an atom is wrong.

True errors can be estimated only where a better structure exists, and such pairs are few. Errors also depend on the resolution, the ordering of the chain, and how the model was refined. Simple rules based on B-factors and occupancy do not capture these effects, and they are often misread by users.

The problem asks for a method that takes a deposited crystal structure and its map and returns a calibrated error for each atom, with a 90 per cent interval. The intervals should contain the truth about nine times out of ten on structures the method has not seen, and the method should say which parts of a binding site it cannot judge.

## Why it matters

Drug design teams use crystal structures to plan ligand changes, and they need to know which atoms in the pocket they can rely on. On day one, a team would check the error estimates for a binding site before choosing which atoms to model a new ligand against.

## The benchmark

Status: **needed**.

Reference errors come from paired structures of the same protein at different resolutions in the wwPDB archive, where the higher-quality structure serves as the reference for the lower one. Pairs are held out by protein family, and a blind set of recent pairs, kept back by the benchmark keepers, gives the final score. The harness reports calibration, interval coverage, and runtime on one 8-core CPU node.

## What exists today

Refinement tools report B-factors and occupancy, and some tools estimate coordinate errors from the diffraction data. These values are useful as rough guides, but they are rarely calibrated against held-out structures. Coverage of reported intervals is seldom tested, and the link between error estimates and ligand placement is not standard.

## Where to start

Collect paired structures of the same protein at different resolutions, and compute per-atom displacements to the higher-quality reference. Fit a model that maps refinement features to the displacement, and calibrate the interval width on held-out families. Report coverage, and flag ligand atoms with wide intervals. Keep the feature set small so that the method stays interpretable.

## What counts

Full credit needs the calibration, coverage and runtime targets on the blind set. Partial credit goes to a method that meets the coverage target on protein backbones and reports its results on ligands and side chains separately.
