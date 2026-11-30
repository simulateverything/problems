---
id: two-fluid-cosmic-ray-hydro-code
title: Two-fluid hydrodynamics code with cosmic-ray pressure on GPUs
short: A fast fluid code that tracks cosmic rays as a second fluid next to the gas, so that their pressure shapes the gas flow.
field: astrophysics
tags:
- cosmic-rays
- two-fluid
- hydrodynamics
- gpu
- galactic-winds
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Simulations of galaxies and remnants could include cosmic-ray pressure in every cell, which changes outflows, the structure of the gas, and star formation.
target:
- metric: Shock and blast wave structure with cosmic-ray pressure vs a reference two-fluid code, density and pressure profiles
  goal: ≤ 2% RMS
- metric: Conservation of total energy and cosmic-ray energy over a run, relative drift
  goal: ≤ 1e-6
- metric: Wall time for a 3D blast wave run on a 256³ grid, one H100 GPU
  goal: ≤ 12 h
compute: A 3D run takes one GPU for half a day. A set of tests takes a GPU node for a week.
starting_points:
- name: Castro
  url: https://github.com/AMReX-Astro/Castro
  note: An astrophysical hydrodynamics code on GPUs, a practical starting point for a new solver.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Cosmic rays are a relativistic gas that carries a sizeable share of the pressure in the Galaxy. They stream along magnetic fields and exchange energy with the thermal gas, which changes how gas flows out of galaxies and how shocks behave. Most simulations ignore the cosmic-ray pressure or treat it simply. A two-fluid code follows the cosmic rays as a separate fluid, with their own transport and energy, and couples it to the gas in every cell. Such codes are slow and hard to validate. The task is to build a GPU two-fluid code that reproduces a reference two-fluid calculation for shocks and blast waves, conserves energy in both fluids, and runs a three-dimensional blast wave in a fraction of a day.

## Why it matters

Galaxy formation teams need cosmic-ray pressure to reproduce galactic winds and the gas in galaxy halos. A GPU code that handles it in full lets them run the models with the physics included instead of parametrised.

## The benchmark

Status: **needed**.

The reference is a published two-fluid calculation of shock tubes and three-dimensional blast waves with cosmic-ray pressure, run on a matched grid. Test set-ups not used in building the code are chosen after the code is frozen. The harness reports the density and pressure errors, the energy drift in both fluids, and the wall time for the 3D blast wave on one H100.

## What exists today

Two-fluid cosmic-ray codes exist and are used in galaxy simulations. They reproduce shock tube tests well and show differences in the cooling and diffusion of cosmic rays between codes. GPU implementations are at an early stage, and few have been checked on a common set of blast waves.

## Where to start

Begin with a one-dimensional shock tube with cosmic-ray pressure and check the jump conditions. Add the cosmic-ray diffusion and streaming terms. Then run a three-dimensional blast wave on a small grid and compare its profiles with the reference. Move to the GPU only after the CPU version passes.

## What counts

Meeting the target means matching the reference profiles to within 2% RMS, conserving energy in both fluids to 10⁻⁶, and running a 3D blast wave in twelve hours on one H100. Partial credit goes to a code that passes the one-dimensional tests only.
