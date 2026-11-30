---
id: gpu-planetary-dynamo-solver
title: GPU solver for planetary dynamos at low viscosity
short: A fast code that simulates the liquid iron core of a planet and the magnetic field that core generates.
field: earth
tags:
- dynamo
- magnetohydrodynamics
- planetary-core
- gpu
- spectral-methods
difficulty: 92
benchmark: needed
status: open
reviewed: false
unlocks: Planetary scientists could test why Earth, Mercury and Ganymede have fields of different strength and behaviour, using many runs instead of one.
target:
- metric: Onset and saturated dipole strength on the standard community dynamo benchmark cases, relative error against the listed reference values
  goal: ≤ 1 %
- metric: Mean relative error of kinetic and magnetic energy vs. a reference code at Ekman number 10⁻⁴, on the held-back benchmark cases
  goal: ≤ 2 %
- metric: Wall time for one run at Ekman number 10⁻⁵ to a statistically steady state, one H100 GPU
  goal: ≤ 7 days
compute: A single low-viscosity run takes weeks on a large cluster with current open codes. An attempt needs a GPU-capable spectral or finite-volume MHD code and many moderate-parameter test runs before the expensive ones.
starting_points:
- name: MagIC
  url: https://github.com/magic-sph/magic
  note: Open spectral code for spherical convection and dynamos, used for planetary core studies.
- name: Rayleigh
  url: https://github.com/geodynamics/Rayleigh
  note: Open spherical-shell convection and dynamo code, a common reference for dynamo work.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The liquid iron core of a planet is a churning, electrically conducting fluid. As it rotates and convects, it can generate a magnetic field, which is how Earth gets its shield against the solar wind. This process is called a dynamo. Simulating it means solving the equations of rotating convection and magnetic induction in a sphere, all at once.

The problem is the range of scales. Real cores have very low viscosity and very strong rotation, so the important flow features are tiny compared with the core. Resolving them needs grids with a huge number of points and runs that span many thousands of rotation periods. Most published dynamo models use parameters far from the real core, and that gap limits what they can say about real planets.

The ask is a solver that runs the dynamo equations in a spherical shell at much lower viscosity than current open codes handle, on GPUs, and that agrees with trusted reference codes on standard test cases.

## Why it matters

Planetary scientists who read magnetometer data from spacecraft compare those measurements with dynamo models. On day one they would run a sweep of core parameters to see which settings produce a field like the one measured. Geophysicists studying the field's history would use the same sweep to test ideas about reversals.

## The benchmark

Status: **needed**.

Reference answers come from published community benchmark cases for spherical dynamos. These list growth rates, critical parameters and energy values computed by several independent codes. The harness runs the candidate on these cases and reports relative error for each listed quantity. A second check compares energies and field structure against a trusted reference code at Ekman number 10⁻⁴, on parameter choices fixed only after the code is frozen. Speed is measured on one H100 GPU.

## What exists today

Open spectral codes such as MagIC and Rayleigh run dynamo models on large CPU clusters and are the usual tools in the field. They reproduce the standard benchmarks well. Reaching the lowest viscosities expected in real cores needs very large compute, so such runs are rare and only a few are usually made per study. GPU support in these codes is still developing.

## Where to start

Begin from an open spectral dynamo code and reproduce the standard benchmark cases on CPU first. Then port the time-stepping and transform kernels to GPU, checking every step against the CPU results. Tune solvers and preconditioners at a moderate Ekman number before going lower. Keep a log of cost per time unit at each resolution, because that cost curve decides which parameter regimes are reachable. Consider mixed precision only after the energies match the reference.

## What counts

The target is met when a solver passes the benchmark accuracy lines and reaches the stated runtime at Ekman number 10⁻⁵. Partial credit goes to a correct GPU port that matches the CPU code on the benchmark cases, and to runs at Ekman number 10⁻⁴ within the accuracy line.
