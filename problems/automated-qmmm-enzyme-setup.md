---
id: automated-qmmm-enzyme-setup
title: Setting up enzyme QM/MM models without an expert in the loop
short: A tool that turns a raw enzyme structure into a ready-to-run quantum and classical model, with the reactive core chosen automatically.
field: biology
tags:
- qm/mm
- enzymes
- system setup
- automation
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Chemists who are not specialists could build enzyme reaction models in an afternoon, and spend their time on the chemistry instead of the input files.
target:
- metric: Fraction of held-out enzymes for which the automated setup matches an expert setup in reactive-core atoms and total charge
  goal: ≥ 90%
- metric: Protonation states of catalytic residues, agreement with expert choices on held-out enzymes
  goal: ≥ 90% of residues
- metric: Wall time from a PDB file to a ready input, one 8-core CPU node
  goal: ≤ 10 min
compute: Writing and testing the setup rules needs a few CPU-weeks of checking across many enzymes. Each setup then runs on a desktop.
starting_points:
- name: AmberTools
  url: https://ambermd.org
  note: Open tools for preparing biomolecular systems and their force field parameters.
- name: Protein Data Bank
  url: https://www.rcsb.org
  note: Source of enzyme structures with bound ligands and cofactors.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A quantum mechanics and molecular mechanics (QM/MM) model treats the chemically active part of an enzyme with quantum methods and the rest of the protein with a simpler classical model. It can show how bonds break and form inside the enzyme. Most of the effort in such a study goes into building the model, not running it.

Setting up a model means deciding which atoms form the reactive core, how the cut across the protein is made, how catalytic residues are protonated, and how the charges are assigned. Each choice can change the answer. Those decisions are usually made by hand, by people who have done it many times, and they are hard to repeat.

The problem asks for a tool that takes a raw enzyme structure and a ligand description, and returns a ready-to-run QM/MM input with its choices logged. The choices should match what experts would pick on enzymes the tool has not seen, and the log should make it clear where a human should check.

## Why it matters

Enzymology and drug design groups use QM/MM to ask how a candidate inhibitor or a mutant changes the chemistry of a target enzyme. On day one, a team could set up a series of mutants in one batch and compare the reactive cores, rather than building each by hand.

## The benchmark

Status: **needed**.

Reference setups are expert-prepared QM/MM inputs for enzymes from published studies, with the core atoms, charges and protonation states recorded. Enzymes are held out by family, and a blind set of recently solved enzymes, held back by the benchmark keepers, gives the final score. The harness compares core selection, total charge and protonation states with the expert setups, and times the run on one 8-core CPU node.

## What exists today

Standard biomolecular setup tools handle protonation, solvation and force field assignment well for ordinary proteins. Reactive-core selection and cut placement are still mostly manual, and most published QM/MM setups are described in prose rather than as code. Some workflow scripts automate parts of the job, but they are tied to particular enzyme classes.

## Where to start

Build a rule set for reactive-core selection from the ligand and nearby residues, then test it on a list of enzymes with known mechanisms. Use a pKa estimator for catalytic residues and check that the total charge is an integer. Place cuts on single bonds away from the active site. Log every choice, so a chemist can see the decisions and change them.

## What counts

Full credit needs the core-matching and protonation targets on the blind set, with the runtime target met on one 8-core node. Partial credit goes to a setup tool that meets the core-matching target on one enzyme class and reports the rest honestly.
