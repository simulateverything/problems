---
id: carbonate-chemistry-gpu-solver
title: A GPU solver for ocean carbonate chemistry
short: A fast, vectorized calculator that turns ocean carbon measurements into pH and CO₂ pressure, so large model runs can use it at every step.
field: climate
tags:
- ocean carbon
- carbonate chemistry
- gpu
- biogeochemistry
- ph
difficulty: 15
benchmark: needed
status: open
reviewed: false
unlocks: Ocean models and data analysis could check pH and surface CO₂ at every grid cell and every time step, at almost no extra cost.
target:
- metric: Agreement with CO2SYS on pCO₂ and pH over the full test set, maximum relative error
  goal: ≤ 10⁻⁴
- metric: Wall time for 10⁶ grid cells, one H100 GPU
  goal: ≤ 1 s per call
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few GPU-hours for development and testing. Most checks run on a laptop CPU.
starting_points:
- name: Kokkos
  url: https://github.com/kokkos/kokkos
  note: A portable C++ layer for CPU and GPU code, if you want one source for both.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Ocean models track dissolved carbon, alkalinity and nutrients. The most useful numbers people take from them are derived ones: the pH of the surface water and the partial pressure of CO₂ above it. Getting these means solving a small set of coupled chemical equilibrium equations, using constants that depend on temperature and salinity.

The solver is small and well understood. It runs at every ocean grid cell and every time step, though. In a global model that means millions of solves per simulated day. Doing this on a GPU without losing accuracy is a real engineering task. So is handling the hard cases, such as very cold water and very low alkalinity, where a naive iteration fails.

This problem asks for a GPU-portable solver that matches the standard reference code across the full range of ocean conditions, and is fast enough to run inside a model.

## Why it matters

Ocean carbon modellers use this calculation every day, and so do people who build pH and CO₂ products from ship and float data. A faster solver lets a model output these fields at every step instead of once a month. Studies of ocean acidification and air-sea CO₂ exchange then use the same chemistry as the reference code.

## The benchmark

Status: **needed**.

The reference is CO2SYS, a widely used and peer-reviewed program for the seawater carbonate system. The test set is a few million input states drawn from public ocean survey data. It covers temperatures from near freezing to 35 °C, salinities from fresh to 40, and the range of alkalinity and dissolved inorganic carbon found in the ocean.

A held-out subset of inputs is kept by the benchmark keepers, so the solver cannot be tuned on it. The harness reports maximum and median relative error in pCO₂ and pH, and the wall time for 10⁶ cells on one H100 GPU and on one 64-core CPU node.

## What exists today

CO2SYS and its ports are trusted and widely used. They run on CPUs, one point or a vector at a time, and were not written for GPU runs inside a model. Several ocean model codes carry their own copies of the same equations. Their behaviour at the extremes of the ocean is less well documented. The gap is less about the equations than about a tested, portable and fast implementation.

## Where to start

Start with a plain reference version in Python that matches CO2SYS on a few hundred cases. Then port it to a GPU framework and check again. Use an iterative root finder with a good starting guess. Decide in advance what the solver returns when it fails, such as at very low alkalinity. Test in double precision first, then single precision, to see how much accuracy is kept. Build the test set from the full range of conditions, not only typical open-ocean values.

## What counts

Meeting all three targets is a full solution. A solver that is accurate but misses the speed target, or the reverse, earns partial credit for the target it meets.
