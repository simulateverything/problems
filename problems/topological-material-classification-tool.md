---
id: topological-material-classification-tool
title: A classifier that flags topological bands from band representations
short: A tool that reads a material's symmetry and band data and flags whether its bands are topological, using a rule set that is checked against known cases.
field: quantum-matter
tags:
- topological-materials
- band-representations
- symmetry
- classification
- electronic-structure
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Materials groups could screen large lists of compounds for topological bands before running expensive surface or transport calculations.
target:
- metric: Agreement with the published topological classification on a held-out set of 50 known compounds, fraction correct
  goal: ≥ 95%
- metric: Wall time per compound from symmetry and band data, one 8-core CPU node
  goal: ≤ 10 s
- metric: Fraction of held-out compounds where the tool returns a label without manual input
  goal: ≥ 98%
- metric: Licence
  goal: OSI-approved, builds from source
compute: Seconds per compound on a laptop CPU, after the electronic structure step.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many materials have bands that are topological, meaning they cannot be smoothly deformed into a trivial atomic picture. Identifying them is a central step in finding new topological materials. The classification can be done from symmetry and band data at high symmetry points, without a full surface calculation.

The rules are known for many symmetry groups, but applying them by hand is slow and error prone. Compounds with several bands, or with bands that touch, need careful bookkeeping.

The task is to write a classifier that takes a compound's symmetry group and band eigenvalues at high symmetry points, applies the band representation rules, and flags the topological bands. It must agree with the published classification on held-out known compounds.

## Why it matters

Materials scientists searching for new topological compounds would use it on day one to sort candidates, so that surface and transport calculations are run only on the likely cases.

## The benchmark

Status: **needed**.

The reference is the published topological classification of known compounds, which is treated as the ground truth. The benchmark keepers choose 50 held-out compounds after the classifier is frozen, and check the labels against the published records. Reference hardware is one 8-core CPU node. The harness reports the label agreement, the run time and the fraction of automatic labels.

## What exists today

Band representation methods give topological classifications for many symmetry groups, and several open codes and online tools apply them. Most work from symmetry eigenvalues at high symmetry points. Automated checks on held-out compounds are less common, and labels can differ when bands touch.

## Where to start

Write the classifier for one simple symmetry group, and check that it reproduces the known labels for a few textbook compounds. Add the eigenvalue input and the band-touching rule. Extend to more symmetry groups, and check the labels against the published classification on a training set. Freeze the rules and run the held-out compounds.

## What counts

Meets the target if the agreement, time and automation lines hold on the held-out compounds. Partial credit goes to correct labels on a few textbook cases in one symmetry group and to a classifier that labels a training set with at least 90% agreement.
