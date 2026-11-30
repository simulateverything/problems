---
id: charged-protonation-state-prep-for-binding
title: Automatic protonation and tautomer states before binding calculations
short: A tool that sets the right charge state and tautomer for each ligand and the nearby protein residues, before a binding calculation starts.
field: biology
tags:
- protonation
- tautomers
- pka
- binding calculations
- preparation
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Binding calculations would start from the correct chemistry without a manual step, which removes one of the most common sources of silent error.
target:
- metric: Fraction of ligands with the correct major protonation state and tautomer, vs a curated expert-checked set of 500 held-out ligands
  goal: ≥ 0.9
- metric: Fraction of ionisable protein residues with pKa within 1 pH unit of experiment, 100 held-out proteins
  goal: ≥ 0.8
- metric: Wall time per ligand and its pocket residues, one 8-core CPU
  goal: ≤ 5 s
- metric: Licence
  goal: OSI-approved, builds from source
compute: Engineering work for a few weeks. The rules can be fitted on a laptop, and tests need only a CPU node.
starting_points:
- name: RDKit
  url: https://github.com/rdkit/rdkit
  note: Cheminformatics toolkit that handles molecule parsing and basic chemistry rules.
- name: OpenFF toolkit
  url: https://github.com/openforcefield/openff-toolkit
  note: Handles ligand chemistry and force field parameters for simulations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Before a binding calculation starts, each ligand and each ionisable residue in the pocket must be given a charge state. Ligands can also exist in several tautomer forms, which differ in where a hydrogen sits. A wrong choice can change the binding energy by more than the precision of the calculation.

The chemistry is well understood, but the answer depends on the environment. A residue buried in a pocket can have a shifted pKa, and the best tautomer may depend on the protein. Simple rules fail on the unusual cases that drug projects care most about.

The task is to build an open preparation step that assigns charge states and tautomers for ligands and nearby residues, and that reports how sure it is for each choice.

## Why it matters

Computational chemists who prepare ligands and proteins before every binding calculation. They use it on day one to set up a batch of ligands and to flag the ones whose charge state is uncertain.

## The benchmark

Status: **needed**.

Use a curated set of ligands whose protonation and tautomer states were checked by experts, and hold out a set of proteins with experimental pKa values. Compare the assigned states with the expert answers and the pKa values with experiment. Time the preparation of each ligand on one CPU node.

## What exists today

Several open and commercial tools assign protonation and tautomers, and they are used in most pipelines. Their accuracy on ligands with unusual groups and on buried residues is less well documented. Few tools report an honest confidence for each choice, which is what a careful user needs.

## Where to start

Start with an existing rule-based tool and measure its errors on a curated set of ligands. Add a confidence score based on how far the two best states are in energy or in predicted pKa. Test buried residues separately, since their pKa shifts are the hardest part. Publish the list of states the tool considers, so a user can see what was not chosen.

## What counts

Meeting all targets earns full credit. Partial credit goes to a tool that meets the ligand target and reports a confidence for each choice, even if the pKa target is missed.
