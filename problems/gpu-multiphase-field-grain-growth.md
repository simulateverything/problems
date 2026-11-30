---
id: gpu-multiphase-field-grain-growth
title: GPU phase-field code for grain growth in metals
short: A fast graphics-card version of a computer model that shows how the crystal grains in a metal grow and merge during heat treatment.
field: materials
tags:
- phase-field
- grain-growth
- gpu
- microstructure
- heat-treatment
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Heat-treatment engineers could simulate a full grain structure in an afternoon, and compare annealing schedules before running a furnace.
target:
- metric: Grain growth rate of a single curved grain against the analytic von Neumann-Mullins law, 2D and 3D
  goal: Error ≤ 3 %
- metric: Mean grain size versus time for 10⁴ grains, against a reference phase-field code on the same input
  goal: Within 5 % at each time
- metric: Wall time for 10⁴ grains to reach a fixed time step count, one H100 GPU
  goal: ≤ 30 minutes
compute: One GPU for each run. The model is a fixed grid with local updates, so runs scale well with the GPU, and a parameter sweep is a set of independent runs.
starting_points:
- name: PRISMS-PF
  url: https://github.com/prisms-center/phaseField
  note: An open phase-field framework for microstructure models, a good reference for the equations and the CPU baseline.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most metals are made of many small crystal grains. During heat treatment, large grains grow at the expense of small ones, and the final grain size sets the strength and toughness of the part. Phase-field models describe these boundaries as smooth fields on a grid, so that grains can merge, split and move without tracking each boundary by hand.

The method is simple in principle, but a realistic grain structure needs many grains and many time steps, and most open codes run on CPUs. Full runs can take days on a cluster, which is too slow for a designer who wants to test several heat-treatment schedules.

The ask is a GPU version of a multi-order-parameter grain growth model. It should match known laws for single grains exactly, and match a reference CPU code on a large grain structure. It should run a realistic case in less than an hour on one GPU.

## Why it matters

Metallurgists and heat-treatment engineers would use it on day one. They would enter an annealing temperature and time, simulate the grain structure that results, and compare it with the grain size they need for strength.

## The benchmark

Status: **needed**.

Reference data are the analytic von Neumann-Mullins law for grain growth in two and three dimensions, which is exact for a single curved grain, and output from a reference phase-field code on a fixed set of inputs. The benchmark keepers hold back a held-out set of initial grain structures that is not released.

The harness reports the single-grain error, the grain size error against the reference over time, and the wall time on one H100 GPU.

## What exists today

Open phase-field frameworks such as PRISMS-PF and MOOSE handle grain growth and related models on CPUs, with parallel runs on clusters. They are well tested, but a full grain structure takes many CPU hours. GPU versions exist for simple single-order-parameter models, but few cover the multi-grain models used for real alloys with full accuracy checks.

## Where to start

Begin with a single-grain test on a circle, and check the growth rate against the von Neumann-Mullins law. Port the local update to the GPU in double precision, then compare with the CPU code on a small grain structure. Add a random initial structure with 10⁴ grains and compare grain size against the reference over time. Keep the input format the same as the CPU code, so that a user can rerun any published case.

## What counts

Meeting the target needs the single-grain check, the grain size agreement and the wall time together. Partial results are a verified GPU port that matches the analytic law for single grains, and a match to the reference code on a small grain structure.
