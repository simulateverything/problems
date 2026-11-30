---
id: learned-qmmm-embedding-charges
title: Learned environment charges for fast QM/MM enzyme simulations
short: Predicts the electric charges that a protein exerts on a reacting centre, so that long simulations do not have to recompute them at every step.
field: chemistry
tags:
- qm-mm
- embedding
- machine-learning
- enzymes
- electrostatics
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Enzyme simulations of nanoseconds instead of picoseconds with a quantum-level active site could become routine, so that slow motions and their effect on reactions can be studied.
target:
- metric: Mean absolute error of the reaction energy vs full QM/MM with exact embedding, held-out enzyme snapshots
  goal: ≤ 1 kcal/mol
- metric: Mean absolute error of the electrostatic potential at the quantum region vs exact embedding, held-out snapshots
  goal: ≤ 2%
- metric: Wall time for 1 ns of QM/MM molecular dynamics of a 15,000-atom enzyme, one H100 GPU plus one 32-core CPU node
  goal: ≤ 3 days
compute: Training needs exact QM/MM embedding data for many enzyme snapshots, which is the costly part. Once trained, the model runs with the dynamics on a GPU and a CPU node.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: Open-source molecular dynamics toolkit suited to running QM/MM dynamics with a learned embedding.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In QM/MM, the protein's electric field acts on the reacting centre and shapes its energy. Computing that field exactly at every step of a dynamics run is the main cost. Simulations are therefore often short, and slow protein motions that control enzymes are missed.

Approximate embeddings are cheaper, but they can shift reaction energies by an amount that matters for the question being asked.

The task is to train a model that predicts the environment charges for the quantum region from the local protein structure, and to show that the dynamics it allows give reaction energies close to exact embedding on held-out snapshots.

## Why it matters

Computational enzymologists who study how protein motion affects catalysis would use it on day one. It makes it practical to check whether a proposed mechanism survives realistic motion, which short runs cannot show.

## The benchmark

Status: **needed**.

Reference data are exact QM/MM embedding energies and fields computed on enzyme snapshots from published simulations. The benchmark keepers hold out enzymes and snapshot sets not used in training. The harness reports reaction energy and field errors on held-out snapshots, and the timing on the stated hardware.

## What exists today

Fixed-charge and polarisable embeddings are standard in QM/MM. Exact embedding is accurate but costly at every step. Learned embedding charges exist in research work for some systems, but are rarely tested on held-out enzymes, and dynamics runs with them are short.

## Where to start

Start with one enzyme where exact embedding charges can be computed for a few hundred snapshots. Train a model that maps local protein geometry to the charges, and compare energies with exact values. Test on snapshots from a second enzyme held out from training. Check energy conservation in short dynamics runs, and report how the error grows with time.

## What counts

Meets the target if the energy, field and timing lines all hold on held-out snapshots. Partial credit goes to a model that meets the energy line on one enzyme with the enzyme named, reported with its limits.
