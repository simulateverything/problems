---
id: gpu-marine-ecosystem-model
title: A GPU port of an ocean ecosystem and carbon model
short: Move a widely used ocean ecosystem model onto GPUs so it runs faster, without changing its answers.
field: climate
tags:
- ocean biogeochemistry
- gpu port
- ecosystem model
- carbon cycle
- performance
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Ocean carbon and nutrient studies could run at full global resolution on one GPU node, instead of a large CPU cluster.
target:
- metric: All tracers vs the CPU code on the same inputs, relative difference after one simulated year, double precision
  goal: ≤ 10⁻⁸ at every grid point
- metric: Wall time per simulated year, same 1° global grid, one H100 GPU compared with one 64-core CPU node
  goal: GPU time ≤ 1/5 of the CPU node time
- metric: Licence
  goal: Open source, builds from source
compute: Developer time, plus a few GPU-hours for testing. A full run takes a few GPU-hours.
starting_points:
- name: MOM6
  url: https://github.com/NOAA-GFDL/MOM6
  note: An ocean model that runs MARBL, useful for a realistic test setup.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Ocean ecosystem models follow many chemical and biological tracers at every grid cell: phytoplankton, zooplankton, nutrients, oxygen and carbon. They run inside a larger ocean model and take a large share of the run time in long carbon studies. Making them faster matters for any experiment that needs many years or many ensemble members.

A port to GPUs is harder than it looks. Each grid cell does irregular, branchy work that depends on the local state. Small differences in the order of operations change the answers, so a fast port that drifts from the CPU code is not useful. The port has to reproduce the CPU results before it can be trusted for speed.

This problem asks for a GPU version of an open ocean ecosystem model that matches the CPU code and runs several times faster on a single GPU.

## Why it matters

Groups studying ocean carbon uptake, oxygen loss and nutrient supply run these models for many simulated years. A GPU port lets them run more experiments in the same time, and makes sensitivity tests and ensembles practical for a small group.

## The benchmark

Status: **needed**.

The reference is the CPU version of the same code, in double precision, on a 1° global grid with a fixed set of physical forcings, such as sunlight, winds and river input. A held-out set of test cases uses forcing choices that were not part of the development set. The benchmark keepers generate these from the frozen CPU code, so the port cannot be tuned on them.

The harness compares every tracer after one simulated year, and reports wall time per simulated year on one H100 GPU and on one 64-core CPU node.

## What exists today

MARBL is used in several Earth system and ocean models, and it runs on CPUs. Ports to GPUs exist for some other ocean and atmosphere components. A full ecosystem model with many tracers and branchy per-cell logic is harder to move, and the current state of any GPU port is not easy to find. Check the latest development branches before starting, so you do not repeat work.

## Where to start

Begin by profiling the CPU code to find where the time goes. Port the most expensive kernels first, and check each one against the CPU output on a single column before going to the full grid. Use a portability layer if you need both CPU and GPU builds. Keep the order of reductions fixed, so that results are reproducible. Measure wall time on both platforms with the same settings.

## What counts

Meeting the accuracy and speed targets is a full solution. A port that matches the CPU code but reaches only part of the speed-up earns partial credit for that target.
