---
id: microed-dynamical-refinement
title: Refining tiny-crystal electron diffraction data without the usual bias
short: A refinement method for electron diffraction from micro-crystals, that accounts for how electrons scatter many times inside the sample.
field: biology
tags:
- microed
- electron diffraction
- refinement
- dynamical scattering
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could solve structures from crystals too small for X-ray work, using a few minutes of data collection, and trust the result.
target:
- metric: R-factor of the refined model against held-out electron diffraction data, with simulated multiple scattering included
  goal: ≤ 0.25
- metric: Atomic positions of the refined model against X-ray reference structures of the same molecules, held-out set
  goal: ≤ 0.2 Å median coordinate error
- metric: Wall time for refinement of one dataset with 200 Ångström-resolution reflections, one H100 GPU
  goal: ≤ 2 h
compute: Developing and validating the method needs a few thousand GPU-hours on public datasets. Each refinement takes a few hours.
starting_points:
- name: Protein Data Bank
  url: https://www.rcsb.org
  note: Source of X-ray reference structures for held-out comparison.
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open quantum chemistry package, not a diffraction code, but useful for building electrostatic references.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Electron diffraction can solve structures from crystals a thousandth the size needed for X-rays, which is useful for molecules that will not form large crystals. It has a serious drawback. Electrons scatter many times inside a thick crystal, and that scrambles the intensities that refinement programs assume are simple.

Simple kinematic refinement, which ignores multiple scattering, gives models that are biased and often wrong in the details of the bonds. Dynamical methods account for the scattering, but they are much slower and need careful parameters for the crystal thickness and the orientation. Many published structures used the simpler method, so their accuracy is uncertain.

The problem asks for a refinement method that takes electron diffraction data from a micro-crystal and refines atomic positions with multiple scattering included. It should reproduce X-ray structures of held-out molecules within a stated error, and it should run fast enough to refine a full dataset on one GPU.

## Why it matters

Structural chemists and drug discovery groups working with small or hard-to-crystallise molecules need reliable structures from micro-crystals. On day one, a team would refine a dataset from a few minutes of microscope time and check whether the bonds and conformation are plausible.

## The benchmark

Status: **needed**.

Reference structures are X-ray structures of the same molecules, deposited in the Protein Data Bank or the Cambridge structure archive, and electron diffraction datasets are public where available. Molecules are held out, and a blind set of recent datasets, kept back by the benchmark keepers, gives the final score. The harness reports the R-factor, coordinate error against the X-ray reference, and wall time on one H100 GPU.

## What exists today

Kinematic refinement tools are open and widely used for electron diffraction. Dynamical refinement is available in a few codes, but it is slow and needs careful crystal parameters. Published electron diffraction structures show bond and conformation errors that are not always caught by the simpler refinement.

## Where to start

Start from an open dynamical scattering code, and make the multiple-scattering step run on the GPU. Refine against the dataset with the crystal thickness as a free parameter. Compare bond geometry with X-ray references for held-out molecules. Test the speed on a dataset before tuning the accuracy.

## What counts

Full credit needs the R-factor, coordinate error and runtime targets on the blind set. Partial credit goes to a method that meets the coordinate error target and documents the crystal parameters it needs.
