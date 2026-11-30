---
id: gpu-friends-of-friends-halo-finder
title: A GPU friends-of-friends halo finder
short: A fast tool that groups simulation particles into dark matter halos on a graphics card, giving the same groups as the standard slow method.
field: cosmology
tags:
- halo-finder
- friends-of-friends
- gpu
- dark-matter
- catalogs
difficulty: 26
benchmark: needed
status: open
reviewed: false
unlocks: Halo catalogs for large simulation outputs could be made in minutes, so each saved snapshot becomes easy to analyse.
target:
- metric: Fraction of particles assigned to the same halo as a reference friends-of-friends code on the same output, measured on one H100 GPU
  goal: ≥ 99.9%
- metric: Time to find halos in a 2048³-particle snapshot, one H100 GPU
  goal: ≤ 5 min
- metric: Halo mass function vs a reference code on the same snapshot, mass range above 10¹² solar masses
  goal: ≤ 0.5% difference
compute: A GPU for the main runs. The reference finder runs on a CPU node for the comparison.
starting_points:
- name: AbacusSummit
  url: https://abacussummit.readthedocs.io
  note: Public documentation for large simulation outputs with halo catalogs, a useful set of test snapshots.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A halo finder groups the particles of a simulation snapshot into halos. The simplest method, friends-of-friends, links any two particles that sit closer than a set distance, and a halo is a connected group. It is simple and robust, but on large snapshots it is slow, since each particle must be compared with many neighbours.

A GPU version can compare many pairs at once and merge groups quickly. The difficulty is in the union step, where groups that touch must be merged without losing or doubling particles, and the memory must fit the full snapshot.

The ask: a GPU friends-of-friends finder that assigns particles to the same halos as the reference code, in a few minutes for a 2048³-particle snapshot on one H100 GPU.

## Why it matters

Simulation groups analyse many snapshots, and halo finding is often the slowest step in the pipeline. On day one, a team would run the finder over a full set of outputs and build the halo catalogs for a mass function study.

## The benchmark

Status: **needed**.

The reference is a validated friends-of-friends code run on the same snapshot on a CPU node. Test snapshots come from simulations with seeds held out and chosen after the finder is frozen. The harness reports the particle assignment agreement, the time for a 2048³-particle snapshot on one H100 GPU, and the halo mass function difference above 10¹² solar masses.

## What exists today

Friends-of-friends finders are used in most simulation pipelines, on CPUs and in some GPU versions. They are accurate and widely trusted. GPU versions are tuned for particular hardware, and their speed on very large snapshots is not always reported. Halo catalogs from different finders can differ in the handling of linked groups.

## Where to start

Take a snapshot from a validated simulation and build the reference catalog on a CPU. Port the pair search to the GPU using a grid of cells that matches the linking length. Check the particle assignment after each stage, and test the union step with groups that touch at cell borders. Measure the time on the largest snapshot that fits in memory, and report the mass function difference.

## What counts

A solution meets the target when the assignment, time and mass function lines are all met. Partial credit goes to a finder that meets the assignment line on a smaller snapshot, or one that meets the time line with an agreement below the target.
