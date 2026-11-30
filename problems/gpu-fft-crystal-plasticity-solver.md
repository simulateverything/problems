---
id: gpu-fft-crystal-plasticity-solver
title: GPU port of an FFT-based crystal plasticity solver
short: A graphics-card version of a fast solver that simulates how the grains in a metal deform under load.
field: mechanics
tags:
- crystal plasticity
- fft
- spectral method
- gpu
- polycrystal
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Materials researchers could run grain-scale simulations of a metal sample in an hour on one workstation graphics card, rather than on a cluster.
target:
- metric: Stress and strain fields against DAMASK on 12 held-out representative volumes, mean relative error
  goal: ≤ 0.5 %
- metric: Wall time for a 256³ voxel polycrystal to 5 % strain, one H100 GPU
  goal: ≤ 15 min
- metric: Licence and build
  goal: Open-source licence approved by the OSI, builds from source on Linux with one command
compute: Development needs one modern GPU, a CPU cluster node to run the reference DAMASK cases, and a few weeks of an engineer's time. Full validation runs take a few GPU-hours.
starting_points:
- name: DAMASK
  url: https://damask.mpie.de
  note: An open spectral crystal plasticity code, and the reference for this comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A polycrystal is a metal made of many small grains, each with its own crystal orientation. When it is loaded, each grain slips along its own crystal planes, and the grains rotate and push on their neighbours. The stresses and strains inside the grains decide where damage starts, so simulating them is useful for engineering.

Spectral solvers use fast Fourier transforms to solve the equations of equilibrium on a regular grid of voxels. They are much faster than standard finite elements for this problem, but the code has many small steps that are not easy to run in parallel. Existing CPU implementations take hours on large volumes.

The task is to port a spectral crystal plasticity solver to graphics cards. It must reproduce the results of an established CPU code for the same volumes and loading, within a small tolerance, and run much faster on one GPU.

## Why it matters

Metallurgists and engineers who study grain-scale damage use these solvers to test how texture and grain shape affect strength. A fast port would let them run many volumes for each alloy.

## The benchmark

Status: **needed**.

The reference is DAMASK run on the same voxel volumes with the same constitutive settings. Keep 12 representative volumes and loading paths out of development, generated after the GPU code is frozen, and compare outputs at several strain levels.

The harness reports the mean relative error for stress and strain fields, and times one 256³ run to 5 % strain on one H100 GPU. The licence and build check runs on a clean Linux machine.

## What exists today

DAMASK and other CPU spectral solvers are well tested and widely used. GPU ports of the basic spectral method exist for simple elastic and single-slip cases. Ports of the full crystal plasticity model with many slip systems are rarer, and few of them are checked volume by volume against a reference code.

## Where to start

Start with the elastic part of the spectral method on a GPU, and check it against the reference on a single voxel volume. Then add a simple single-slip plasticity law, and compare after a few load steps. Port the full set of slip systems next, using the reference outputs at each step. Finally, time the complete solver on a 256³ volume and compare the full set of held-out cases.

## What counts

A port that meets all three targets counts as a full solution. Partial credit is given for a GPU solver that matches the reference within the stated error for elastic-plastic runs with a single slip family, or for one that meets the timing target on the stated volume without the full slip set.
