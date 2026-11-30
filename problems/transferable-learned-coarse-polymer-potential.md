---
id: transferable-learned-coarse-polymer-potential
title: Learned coarse-grained potential that transfers across polymer chain lengths
short: A machine-learned bead potential for polymers, trained once and then trusted on chain lengths it never saw in training.
field: soft-matter
tags:
- machine learning
- coarse-graining
- polymer
- potential
- transferability
difficulty: 74
benchmark: needed
status: open
reviewed: false
unlocks: A single trained model could predict melt properties for a new polymer family across chain lengths, instead of one fit per chain length.
target:
- metric: Radius of gyration and bead structure factor, for chain lengths not in training, against an atomistic reference
  goal: ≤ 5 % deviation
- metric: Melt viscosity or chain relaxation time, against a long reference run of the same chemistry
  goal: ≤ 25 % deviation
- metric: Speed of the coarse model, relative to atomistic MD of the same system, one H100 GPU
  goal: ≥ 100 times faster
- metric: Licence
  goal: OSI-approved, builds from source
compute: Training data needs atomistic reference melts, which take days of GPU time each. Training the model takes about a week on a small GPU cluster.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Runs the trained potential in the coarse melt and is the standard target for learned pair and many-body models.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A coarse potential is the rule that tells bead model particles how to push and pull on each other. Hand-made rules are fast but often wrong for chains that differ from the training case. Machine learning can fit a richer rule, but a fit that works for one chain length may fail for another.

Transferability is the central challenge. A polymer's behaviour changes with chain length, and a model must keep that change right. Long chains are also expensive to reference, so most training data comes from short ones. A model that looks accurate on short chains can then drift on long chains.

The task is a learned potential that predicts chain size, structure and melt dynamics for chain lengths it has not seen. It must match atomistic references, remain fast in a bead simulation, and be checked on held-out lengths.

## Why it matters

Polymer designers want to know how a plastic will flow at production chain lengths, which are often too long to simulate atomically. On day one, a transferable model lets them screen chain lengths for a new material with one trained model.

## The benchmark

Status: **needed**.

The reference is a set of atomistic melts of one polymer family, at several chain lengths, generated with a public force field. The held-out part is a set of longer chains that are not used in training. The harness compares chain size and structure factor on the held-out chains, checks melt viscosity or relaxation time against a long reference run, and measures speed on one H100 GPU.

## What exists today

Machine-learned coarse potentials exist for simple liquids and for some polymer models. They work well inside the training range. Transfer to much longer chains, and checks on melt dynamics, are much less common. Most published results report static structure only.

## Where to start

Start with a single polymer family and atomistic melts at three short chain lengths. Build a coarse dataset of forces and structure. Train a simple pair-and-angle model first, and check transfer to a fourth length. Then add many-body terms and chain-length features. Validate dynamics with short relaxation runs before any long ones.

## What counts

A model meets the target if it passes the held-out structure, dynamics and speed lines together. Partial credit goes to a model that passes the structure line on held-out chain lengths, even if dynamics misses.
