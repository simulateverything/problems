---
id: crystal-novelty-and-duplicate-checker
title: Fast novelty and duplicate checker for crystal structures
short: A tool that tells whether a new crystal structure is really different from the structures already in the known databases, or is a copy of one.
field: materials
tags:
- crystal-structure
- structure-matching
- novelty
- databases
- materials-informatics
difficulty: 12
benchmark: needed
status: open
reviewed: false
unlocks: Anyone who proposes a new material could show, in seconds, whether it is new, which makes claims of novelty easy to check.
target:
- metric: Duplicate detection on a set of known pairs of equivalent structures, with rotations, scaling and atom relabelling
  goal: ≥ 99 % of pairs found
- metric: False duplicates on a held-out set of structures known to be distinct
  goal: ≤ 0.5 %
- metric: Time to check one structure against a database of 10⁵ structures, one 16-core CPU node
  goal: ≤ 1 second
compute: A CPU node with a prepared index of the database. Building the index takes a few hours; each check is then fast.
starting_points:
- name: pymatgen
  url: https://github.com/materialsproject/pymatgen
  note: An open Python library for crystal structures that includes structure matching, a useful reference for the comparison rules.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A generated crystal is only interesting if it is new. Many proposed structures are the same crystal as a known one, written with a different unit cell, a shifted origin or a relabelled atom. Counting these as new inflates the number of discoveries and makes the results of generative models look better than they are.

Comparing two crystals is a geometry problem: their unit cells, their atom positions and their symmetry must be matched, while allowing for rotations, scaling and small noise. Done naively, the check is slow for large databases, and small differences in tolerance can give different answers.

The ask is a checker that takes a crystal structure, compares it against a large database, and reports whether it is a duplicate of a known structure, with a clear tolerance. It must find known duplicates and must not flag distinct structures as duplicates.

## Why it matters

Teams that propose new materials, and journal reviewers who check novelty claims, would use it on day one. They would run each proposed structure against the known database, and drop the copies before spending time on them.

## The benchmark

Status: **needed**.

Reference data are pairs of structures known to be equivalent, built from published databases by applying random rotations, scaling and relabelling, and pairs known to be distinct, taken from the same databases. The benchmark keepers hold back a held-out set of pairs that is not released. The harness reports the detection rate and false duplicate rate on this set, and times one check against a database of 10⁵ structures on one 16-core CPU node.

## What exists today

Structure matching is built into several open libraries, such as pymatgen, and it is widely used for database deduplication. Its tolerances are set by hand, and performance on very large databases depends on the indexing. No published test reports the false duplicate rate on a held-out set for these tools, as far as I know.

## Where to start

Write a reduced cell and symmetry-based fingerprint for each structure, and index the database by it. Match candidates with the full comparison, which handles rotations, scaling and relabelling. Build a set of known equivalent and distinct pairs from a public database. Tune the tolerance on one part of the set, and report the rates on the rest.

## What counts

Meeting the target needs the detection rate, the false duplicate rate and the check time together. Partial results are a checker that finds known equivalent pairs in a small database, and a tolerance setting with a measured false duplicate rate.
