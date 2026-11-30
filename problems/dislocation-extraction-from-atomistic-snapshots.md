---
id: dislocation-extraction-from-atomistic-snapshots
title: Automatic extraction of dislocations from atomistic snapshots
short: A tool that finds the dislocation lines in a snapshot of atoms and reports their direction and strength.
field: mechanics
tags:
- dislocations
- defect analysis
- atomistic
- burgers vector
- image analysis
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could track dislocations through long molecular dynamics runs automatically, rather than by hand, and compare them directly with mesoscale models.
target:
- metric: Fraction of dislocation lines found, against manually labelled ground truth on 30 held-out snapshots
  goal: ≥ 95 %
- metric: Burgers vector error for identified lines, against labelled ground truth
  goal: ≤ 5 % of the magnitude, with the correct sign
- metric: Time per snapshot of 10⁶ atoms, one 16-core CPU node
  goal: ≤ 60 s
compute: Development needs a few hundred molecular dynamics snapshots with dislocations, which can be generated in an afternoon on a CPU node. The analysis itself runs on a laptop or small node.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Produces the atomistic snapshots and common structure-identification outputs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Dislocations are line defects in a crystal. In a simulation of millions of atoms, they show up as a tangle of lines, but the atoms around them are only slightly out of place. Finding the lines and measuring their Burgers vector, which describes how far the lattice is shifted, is tedious when done by hand.

Existing tools can flag atoms that are not in a perfect lattice, and some can trace lines through them. They often break the lines at junctions, mislabel dislocations near surfaces, and struggle with thermal noise at high temperature. They also tend to report line segments without a clean Burgers vector for each.

The task is a robust extraction tool. It should take a snapshot, return a set of dislocation lines with a Burgers vector and a character for each, and handle junctions and thermal noise. It must also be checked against hand-labelled cases it has never seen.

## Why it matters

Atomistic modelers use dislocation counts and line lengths to test whether their potentials reproduce known plasticity. A reliable extraction tool gives them those numbers for every snapshot in a run.

## The benchmark

Status: **needed**.

Reference labels come from snapshots of several metals, traced by hand by experts who mark each dislocation line and assign its Burgers vector. Keep 30 snapshots as a blind set held by the benchmark keepers, including at least two temperatures not seen during tuning. Labels are fixed before the tool is run.

The harness reports the fraction of lines recovered, the Burgers vector error, and the processing time on a 16-core CPU node.

## What exists today

Common open tools can flag non-lattice atoms and build dislocation lines from them. They work well on clean, low-temperature cases and on simple junctions. Accuracy drops at high temperature, near free surfaces and at dense junctions, and manual checks are still common in published work.

## Where to start

Start from an existing defect-identification method and write a script that builds lines from flagged atoms. Test it on a single straight dislocation first, then on a pair of dislocations with a junction. Add a thermal noise filter and check whether recovered Burgers vectors match the labels. Then test on a snapshot with a free surface. Report the failure cases so the next round of work can target them.

## What counts

A tool that meets all three targets counts as a full solution. Partial credit is given for a tool that meets the recovery target on snapshots without junctions, or that meets the Burgers vector target on at least three of the five metals in the held-out set.
