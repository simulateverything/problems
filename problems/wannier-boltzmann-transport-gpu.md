---
id: wannier-boltzmann-transport-gpu
title: GPU Boltzmann transport from Wannier bands on dense grids
short: A fast GPU code that turns a material's electron bands into electrical and thermal conductivity on a very fine momentum grid.
field: quantum-matter
tags:
- boltzmann transport
- wannier functions
- gpu
- conductivity
- band structure
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Materials teams could screen transport properties for many candidate metals in an afternoon, before measuring any of them.
target:
- metric: Electrical and thermal conductivity vs a reference CPU Boltzmann code, same Wannier bands, relative error
  goal: ≤ 1 %
- metric: Wall time for one conductivity tensor on a 300 × 300 × 300 k-grid, one H100 GPU
  goal: ≤ 60 s
- metric: Energy-window convergence for a fixed set of bands, max change when the grid is doubled
  goal: ≤ 1 %
compute: Sums over a dense momentum grid of band velocities and lifetimes, once per temperature and chemical potential. One GPU is enough for a single material.
starting_points:
- name: Wannier90
  url: https://wannier.org
  note: The standard open code that builds the Wannier bands this kind of transport code reads.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Electrical and thermal transport in a metal depend on how fast its electrons move and how long they keep moving. Given a good band structure, a Boltzmann calculation gives both. The difficulty is resolution: the answer needs a very fine grid of momenta, and a coarse grid gives wrong numbers that look plausible.

Wannier-function methods can interpolate a band structure onto a dense grid cheaply. Once that is done, the Boltzmann sums are simple, but there are many of them, one for each temperature and chemical potential. Existing tools are usable but slow for dense grids and large sweeps.

The task is a GPU code that takes Wannier bands and returns the conductivity tensors, with the Seebeck coefficient, over a temperature and doping scan. It should be checked against a trusted CPU code and should show convergence with grid size.

## Why it matters

Materials engineers use these numbers to screen thermoelectric and conducting materials. Teams who study metals need them to compare a band model with measured resistivity, and a fast code lets them check many candidates.

## The benchmark

Status: **needed**.

Reference data come from a trusted CPU Boltzmann code run on the same Wannier bands and grids. The benchmark uses materials and scan ranges fixed after the code is frozen, plus a second set of Wannier models held back for the final check. The harness reports the conductivity error, the grid convergence, and the wall time for one tensor on one reference GPU.

## What exists today

Several CPU codes compute Boltzmann transport from Wannier or interpolated bands, and they are widely used and trusted. Their cost grows fast with grid size and with the number of temperatures. GPU versions exist for some parts of the calculation, but a full, validated GPU workflow is less common.

## Where to start

- Take one simple metal with Wannier bands, and reproduce the reference conductivity on a modest grid.
- Increase the grid size, and check the convergence of the answer.
- Move the band velocity and sum kernels onto the GPU, and time each part.
- Add the Seebeck coefficient, and run a temperature and doping scan.

## What counts

Meeting the agreement and speed targets on the held-out materials earns full credit. A GPU code that matches the reference for one material earns partial credit.
