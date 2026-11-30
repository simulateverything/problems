---
id: macrocycle-generator-with-shape-checks
title: Generating macrocyclic drug candidates that adopt realistic shapes
short: A generator for large ring-shaped molecules, which checks that each candidate can fold into a shape a drug could use.
field: biology
tags:
- macrocycles
- generative models
- conformers
- drug design
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Drug teams working on hard targets, such as protein surfaces, could explore macrocycle designs on a computer and spend lab effort only on promising ones.
target:
- metric: Fraction of generated macrocycles with a low-energy conformer whose ring shape matches a quantum-chemical reference within a set tolerance
  goal: ≥ 90%
- metric: Novelty of generated macrocycles against a fixed reference library, held-out evaluation
  goal: ≥ 80%
- metric: Time to generate and shape-check 5,000 macrocycles, one H100 GPU plus one 16-core CPU node
  goal: ≤ 12 h
compute: Training the generator and building the shape check needs thousands of GPU-hours. Generation and checking take hours.
starting_points:
- name: RDKit
  url: https://www.rdkit.org
  note: Open toolkit for ring handling, conformer generation and force field checks.
- name: xtb
  url: https://github.com/grimme-lab/xtb
  note: Open semi-empirical code for checking ring conformers against a reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Macrocycles are large ring molecules. Many natural products are macrocycles, and they can bind shapes that small molecules cannot, such as broad protein surfaces. They are also hard to make, and their shape depends on subtle ring strain and folding. A generator that proposes macrocycles without checking their shapes will produce many that cannot fold the way a design needs.

Ring size, flexibility and the many ways a large ring can fold make the conformer space huge. Standard conformer search tools miss some low-energy shapes, and a shape check that is too slow cannot be run on every candidate. Generators trained on small molecules also tend to propose macrocycles that are too flat or too strained.

The problem asks for a generator of macrocycles, with a fast shape check that rejects candidates whose low-energy shapes are not realistic. The check should agree with a quantum reference on fresh macrocycles, and the generator should still produce varied, novel rings.

## Why it matters

Drug teams working on protein-protein interfaces and hard targets use macrocycles as a way to bind large surfaces. On day one, a team would generate a set of macrocycles on a chosen scaffold and send the shape-checked ones to a conformer study.

## The benchmark

Status: **needed**.

Reference shapes come from quantum-chemical conformer searches on macrocycles, made with an open code such as xtb or a DFT code at a fixed level of theory. Training uses public macrocycle structures, and the final check runs on a blind set of macrocycles generated after the code is frozen. The harness reports the fraction with a matching low-energy shape, novelty against a fixed reference library, and runtime on one H100 GPU and one 16-core CPU node.

## What exists today

Open conformer generators handle macrocycles reasonably well for typical ring sizes, and some generators include ring-specific rules. Their shape checks often rely on force fields, which can miss strain that a quantum calculation would show. Generative models for macrocycles are few and are tested on small reference sets.

## Where to start

Train a generator on public macrocycle structures and ring-closing reactions, then check each candidate with a conformer search and a fast force-field filter. Calibrate the filter on a set of quantum-chemical shape references, and apply a semi-empirical check near the threshold. Report novelty against a fixed reference library.

## What counts

Full credit needs the shape, novelty and runtime targets on the blind set. Partial credit goes to a generator that meets the shape target on common ring sizes and reports its results on large rings separately.
