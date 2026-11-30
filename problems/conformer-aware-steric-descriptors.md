---
id: conformer-aware-steric-descriptors
title: Conformer-aware steric descriptors for bulky catalyst ligands
short: Measures how crowded a catalyst's metal centre is, averaged over the ways a bulky ligand can move, so that designs can be compared by sterics.
field: chemistry
tags:
- ligands
- sterics
- descriptors
- conformers
- catalysis
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Ligand designers could measure and compare steric crowding fairly across many flexible ligands, instead of using a single frozen structure.
target:
- metric: Correlation of the descriptor with measured selectivity differences for held-out ligand series
  goal: ≥ 0.7
- metric: 'Pass/fail: descriptor is averaged over a stated conformer ensemble, with the ensemble reproducible from the same input'
  goal: 'Yes'
- metric: Time to compute descriptors for 200 ligands of up to 60 atoms, one 16-core CPU node
  goal: ≤ 2 hours
compute: Needs a conformer search and a short geometry optimisation for each ligand, then the descriptor. This runs on a CPU node for a library of a few hundred ligands.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Bulky ligands control how a metal catalyst selects between products. Chemists describe that bulk with steric measures, such as the cone angle, which are usually computed from a single structure. A flexible ligand can take many shapes, and the single structure may not be the one that matters.

Averaging over the conformers that are populated in solution gives a better measure, but the averaging is rarely done in a standard way, so values from different groups cannot be compared.

The task is to write a reproducible steric descriptor that averages over a stated conformer ensemble, and to show that it tracks measured selectivity differences for held-out ligand series.

## Why it matters

Catalyst designers choosing bulky ligands for selective reactions would use it on day one. A common descriptor lets them compare ligand families from different papers.

## The benchmark

Status: **needed**.

Reference data are measured selectivity differences for published ligand series, with the reaction and conditions recorded. The benchmark keepers hold out ligand series not used in tuning the ensemble settings. The harness reports the correlation on held-out series and checks that repeated runs on the same input return the same descriptor.

## What exists today

Steric descriptors such as the cone angle and buried volume are widely used. They are computed from one structure or from a simple model, and they can miss the effect of flexibility. Conformer-averaged versions exist in research work, but they are not standard.

## Where to start

Start with a set of ligands with well-measured selectivity in one reaction. Build a conformer ensemble with a fixed search and energy cut-off. Compute the descriptor for each conformer and average with a Boltzmann weight. Compare with the single-structure descriptor. Test on a held-out ligand series, and fix every setting before the test.

## What counts

Meets the target if the correlation, reproducibility and timing lines all hold on held-out series. Partial credit goes to a descriptor that is reproducible and beats the single-structure descriptor, even if the correlation misses target.
