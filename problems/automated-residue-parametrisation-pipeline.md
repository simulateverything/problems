---
id: automated-residue-parametrisation-pipeline
title: An automated pipeline that fits force field parameters for new residues
short: A repeatable workflow that takes a new amino acid or modified residue and produces a checked set of simulation parameters for it, with the steps recorded.
field: biology
tags:
- parametrisation
- force field
- workflow
- automation
- reproducibility
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Researchers working on unusual residues, such as cofactor-linked or non-standard amino acids, could get parameters in an afternoon instead of building them by hand.
target:
- metric: Agreement of the generated torsion and charge parameters with a hand-fitted reference set, 25 held-out residues
  goal: energy MAE ≤ 0.5 kcal/mol on the test conformers
- metric: Fraction of held-out residues where the pipeline runs end to end without manual edits
  goal: ≥ 0.9
- metric: Wall time for one residue, one 8-core CPU node, excluding the quantum calculations
  goal: ≤ 30 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: Engineering work for a few weeks. Each residue needs a few CPU-days of quantum calculations.
starting_points:
- name: OpenFF toolkit
  url: https://github.com/openforcefield/openff-toolkit
  note: Handles chemistry and parameter assignment in a scriptable way.
- name: RDKit
  url: https://github.com/rdkit/rdkit
  note: Conformer generation and molecule handling for the reference set.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A simulation of an unusual amino acid needs a full set of parameters before it can run. Today these are usually built by hand, with a long chain of choices about atom types, charges and torsions. Each step is easy to get slightly wrong, and the record of what was done is often lost.

The work is mostly careful engineering. Quantum reference calculations must be run the same way each time, torsion scans need the right grid, and the fitted terms must be tested against the rest of the force field. A pipeline that makes these choices visible is more useful than a clever fit.

The task is to build an open workflow that takes a new residue and produces checked parameters with a record of every step, and that reproduces hand-fitted parameters for held-out residues.

## Why it matters

Researchers who simulate non-standard amino acids and modified residues, and who need parameters that others can check. They use it on day one to build a set of parameters for a new residue, with the steps saved for review.

## The benchmark

Status: **needed**.

Use a set of residues with hand-fitted parameters from published work as the reference, and hold out 25 residues that were not used in building the pipeline. Run the pipeline on each residue without manual edits, count the runs that finish, and compare the energies on the test conformers. Time one residue on one CPU node, excluding the quantum calculations.

## What exists today

Parameter tools for small molecules are widely used, and some handle protein residues. Hand-fitting remains common for modified amino acids, and the steps are rarely recorded in a form others can rerun. A documented, repeatable pipeline that reproduces hand-fitted parameters on held-out residues is less common.

## Where to start

Write the pipeline as a sequence of steps with saved inputs and outputs at each stage. Start with the residues that have hand-fitted references, and check that the pipeline reproduces them before adding new ones. Record every choice of atom type and torsion grid in a file. Report the residues where the pipeline needed manual edits, since those show where it should improve.

## What counts

Meeting all targets earns full credit. Partial credit goes to a pipeline that meets the end-to-end target on held-out residues, even if the energy agreement is looser.
