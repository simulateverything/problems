---
id: gpu-ddd-micron-scale-volumes
title: GPU discrete dislocation dynamics for micron-scale volumes
short: A graphics-card version of the detailed dislocation simulation that can run blocks of metal about a micron across.
field: mechanics
tags:
- discrete dislocation dynamics
- gpu
- plasticity
- micron scale
- parallel computing
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Metal researchers could run realistic plasticity tests on small samples overnight, and compare them with micro-pillar experiments at the same size.
target:
- metric: Flow stress and dislocation density against a reference CPU DDD code on 10 held-out micron-scale cases, relative error
  goal: ≤ 10 %
- metric: Wall time for a 1 µm³ copper-like volume to 2 % strain, one H100 GPU
  goal: ≤ 6 h
- metric: Scaling efficiency from 1 to 8 GPUs on a 4 µm³ volume, one 8-GPU node
  goal: ≥ 60 %
compute: Development needs at least one modern GPU and a reference CPU DDD code on a cluster to produce check runs. A full study of many cases needs several GPU-days.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Shows how to structure a parallel particle code with GPU kernels, a similar problem in its data layout.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Discrete dislocation dynamics follows each dislocation as a curved line through a block of metal. It computes the forces between lines, the forces from applied load and the forces at obstacles, then moves the lines forward in time. Its results are trusted for micron-scale plasticity, which is the scale of small test samples.

The problem is that the standard codes are built for CPU clusters. The main costs are the long-range force sums between line segments, the remeshing of lines as they grow and tangle, and the handling of junctions. A simulation of a micron-sized volume to a few percent strain can take days on a large cluster.

The task is to build a GPU code that keeps the physics of a reference CPU code. It must run the same cases with the same answers, within a small tolerance, and run much faster on a single GPU. Good scaling across several GPUs is also needed.

## Why it matters

Experimentalists who test micro-pillars and thin films use these simulations to interpret size effects. Fast runs would let them match a simulation to a sample on the same schedule as the test.

## The benchmark

Status: **needed**.

Check cases come from a reference CPU DDD code on fixed micron-scale volumes with several loading paths. Keep 10 loading and orientation combinations as a blind set held by the benchmark keepers, generated after the GPU code is frozen, and fix the reference outputs before the code is run on them.

The harness compares flow stress and dislocation density at fixed strain, and times one run to 2 % strain on one H100 GPU. Scaling is measured on a 4 µm³ volume across 1 to 8 GPUs.

## What exists today

Several CPU DDD codes are used in research and are trusted for micron-scale work. Partial GPU ports exist for some force routines, but the full dynamics, remeshing and junction handling are still mostly on the CPU. Speed-ups reported for such hybrid codes are real but limited, and no open GPU code covers all of the physics at full scale.

## Where to start

Start by profiling a reference CPU DDD code on a small volume to find the most costly parts. Port the long-range force sum first, since it is simple to check against the CPU result. Then move the segment-level work and check each step against the CPU output for a fixed random seed. Leave remeshing and junctions for last, and test them on single-junction cases before scaling up.

## What counts

A code that meets all three targets counts as a full solution. Partial credit is given for a single-GPU code that meets the accuracy target on at least five held-out cases, or for one that meets the timing target on a volume smaller than 1 µm³.
