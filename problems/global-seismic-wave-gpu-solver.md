---
id: global-seismic-wave-gpu-solver
title: GPU solver for global seismic waves in 3D Earth models
short: A fast, open solver that simulates earthquake waves travelling through the whole planet, from crust to core.
field: earth
tags:
- seismology
- wave-propagation
- spectral-element
- gpu
- global-earth
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Seismologists could test a new Earth model against many recorded earthquakes in days instead of months, and see which features of the interior the waves really need.
target:
- metric: 'Accuracy: seismogram envelope error against SPECFEM3D_GLOBE on the same mesh, source and Earth model, for periods down to ten seconds'
  goal: ≤ 2 %
- metric: Wall time for a 1-hour global simulation at 10 s minimum period, one H100 GPU
  goal: ≤ 12 hours
- metric: Peak device memory for the 10 s global mesh, one H100 GPU
  goal: ≤ 80 GB
compute: One global run at 10 s needs a mesh of hundreds of millions of grid points and many hours on one GPU. Checking against a reference code means running the same mesh and source on both sides.
starting_points:
- name: SPECFEM3D
  url: https://github.com/SPECFEM/specfem3d
  note: Its global spectral-element code is the usual open reference for this problem.
- name: SeisSol
  url: https://github.com/SeisSol/SeisSol
  note: A discontinuous Galerkin alternative with a different accuracy and cost trade-off.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Earthquake waves carry information about the whole planet. They bend, reflect and slow down as they pass through the crust, the mantle and the liquid outer core. To read that information, you need a computer model that can predict the waves for any proposed Earth structure, and that model has to be accurate at the periods where the signal lives.

The hard part is cost. Global simulations at short periods involve billions of degrees of freedom, and they must include topography, attenuation (the loss of wave energy to heat) and the shape of the Earth. The existing open solvers run well on large CPU clusters, but they do not fit on a single modern GPU at the resolution that seismologists want. That limits how many Earth models can be tested.

The problem is to build a global wave solver that runs on one GPU, reproduces a reference solver's seismograms within a small misfit, and fits in the memory of that GPU. The solver should accept standard 3D Earth models and handle the liquid core correctly.

## Why it matters

Seismic observatories, tsunami warning centres and groups that build Earth models use global wave predictions to judge what a station should record. On day one, a group could load a candidate mantle model, run a catalogue of past earthquakes overnight, and rank the models by how well they match the data.

## The benchmark

Status: **needed**.

Reference seismograms come from SPECFEM3D_GLOBE run on identical meshes, sources and Earth models. Recorded waveforms for past large earthquakes can be pulled from the IRIS Data Management Center (https://www.iris.edu) as a secondary check. The held-out part is a set of source locations and depths chosen by the benchmark keepers after the code is frozen, so the solver cannot be tuned to them. The harness reports envelope misfit per station and component, wall time and peak memory, on one H100 GPU and one 64-core CPU node.

## What exists today

SPECFEM3D_GLOBE is the established open global solver. It is accurate and well tested, but it is designed for large clusters, and a single-GPU run at short periods is not practical today. SeisSol and other discontinuous Galerkin codes handle complex geometry well but have not been shown to match global runs at the same cost. Most research uses coarser periods or reduced physics to stay within budget.

## Where to start

Start by reproducing one reference global simulation with the existing solver, and record its wall time and memory. Port the most expensive kernels, the element-wise stiffness products and the time loop, to the GPU, and check each stage against the CPU output at every step. Then add the crust, attenuation and topography one at a time, and recheck misfit after each addition. Reuse the reference mesher's output at first rather than writing a new mesher.

## What counts

Meeting the misfit and memory lines earns full credit. Partial credit goes to a verified single-GPU run at a coarser period, or to a GPU port that matches the reference exactly on a regional mesh.
