---
id: rna-magnesium-ion-site-prediction
title: Where metal ions sit in an RNA structure, predicted from its shape
short: A tool that predicts the positions of magnesium ions bound to an RNA, which are often needed to get its shape right.
field: biology
tags:
- rna
- magnesium ions
- ion binding
- structure
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Structural modellers could place ions correctly from the start, instead of adding them by hand and guessing.
target:
- metric: Fraction of experimentally observed magnesium ion sites in held-out RNAs that the tool predicts within 2 Å
  goal: ≥ 60%
- metric: Average number of predicted ion sites per RNA that have no observed counterpart, held-out RNAs
  goal: ≤ 3
- metric: Time for a 200-nucleotide RNA structure, one 8-core CPU node
  goal: ≤ 1 min
compute: Building the site model needs a few CPU-hours on experimental RNA structures. Each prediction is quick.
starting_points:
- name: Protein Data Bank
  url: https://www.rcsb.org
  note: Source of RNA structures with observed magnesium ions.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Magnesium ions are small, positively charged atoms that bind to the negatively charged backbone of RNA. They help hold the shape together, and they are often needed for the RNA to fold and act. In many experimental structures they are visible, but in predicted structures they are usually missing, which makes the shape less accurate.

Placing an ion correctly is hard, because the ion binds through water molecules and can sit in several places close to the backbone. Simple rules that look for oxygen-rich pockets give too many candidates. Tools that use electrostatics are more accurate but need the right charges and the right geometry.

The problem asks for a tool that takes an RNA structure and returns the most likely magnesium ion sites, with a score for each. It should be quick enough to run on every structure in a set, and it should not add more ions than the RNA needs.

## Why it matters

Structural modellers and RNA drug teams need ions in place before they relax a model or test a ligand. On day one, a team would add predicted ions to a model before a short simulation, and check that the RNA holds its shape.

## The benchmark

Status: **needed**.

Reference ion positions come from experimental RNA structures in the Protein Data Bank that include observed magnesium ions. RNAs are held out by family, and a blind set of recent RNA structures held back by the benchmark keepers gives the final score. The harness reports the fraction of observed sites recovered within 2 Å, the number of extra predicted sites, and runtime on one 8-core CPU node.

## What exists today

Rule-based and electrostatic site finders are open and quick, and they recover many sites in well-resolved structures. They tend to add extra sites, and their accuracy falls in low-resolution or predicted structures. Few tools are tested on held-out families, and the ion environment depends on the buffer, which is often not recorded.

## Where to start

Compute electrostatic and geometric features around phosphate-rich regions, and train a classifier on observed magnesium sites. Use family-level splits to test. Add a penalty for sites that clash with the RNA, and cap the number of ions per structure. Report results separately for experimental and predicted structures.

## What counts

Full credit needs the recovery, extra-site and runtime targets on the blind set. Partial credit goes to a tool that meets the recovery target on experimental structures and reports the extra-site count honestly.
