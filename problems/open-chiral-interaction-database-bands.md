---
id: open-chiral-interaction-database-bands
title: Open database of chiral interactions with uncertainty bands
short: A shared, versioned collection of nuclear force models, each with its stated uncertainty, that anyone can download and compare.
field: nuclear
tags:
- database
- chiral-eft
- nuclear-forces
- uncertainty
- reproducibility
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could compare interactions on the same footing in minutes, rather than by hunting for files from old papers.
target:
- metric: Fraction of published interactions in the database that reproduce their stated scattering χ² when rerun
  goal: ≥ 95%
- metric: Time to download and read one interaction file with its bands, a laptop with a standard internet connection
  goal: ≤ 2 min
- metric: 'Test: each entry has a version, a license statement, and the code used to generate it'
  goal: Pass
compute: Storage and light compute. Rerunning the entries needs a CPU node for the scattering checks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many nuclear force models have been published, and each comes with a few files, a set of parameters, and a short description. Those files are often hard to find, out of date, or missing the uncertainty information needed to compare models. A researcher who wants to test a new idea must often rebuild an old model from the paper. The problem asks for a shared database of chiral interactions, where each entry has a version, its parameters, its uncertainty bands, the code used to generate it, and a rerun of its scattering test. The database should make it easy to add new entries and to flag outdated ones.

## Why it matters

Theorists and experimentalists who compare predictions would use the database to choose a set of interactions for a study. On day one, a user selects three published models, downloads them with their bands, and compares their predictions for one observable.

## The benchmark

Status: **needed**.

Reference values are the scattering χ² and observable values published with each interaction. The benchmark fixes the list of entries before the freeze. A held-out set of entries, contributed by volunteers after the freeze, is used to test whether new entries can be rerun. The harness reruns each entry's scattering test on one 64-core CPU node, compares the results with the published values, and checks the metadata.

## What exists today

A few groups publish their interaction files on their own websites, and some are archived with journal supplements. There is no single open place that gathers these models with their uncertainties and rerun tests. The gap is curation and standards more than physics. Most users still rebuild models from papers.

## Where to start

Collect three or four widely used chiral interactions, with their files and the published χ² values. Write a small schema for each entry: parameters, version, uncertainty bands, generator code, and license. Rerun the scattering test for each entry and record any mismatch. Publish a simple index page that lists the entries, and add a rule that flags entries whose rerun fails. Invite groups to contribute entries through a documented process.

## What counts

The target is met when at least 95% of entries reproduce their published χ², every entry has the required metadata, and a download and read is quick. Partial credit goes to a database with a few verified entries and a working schema.
