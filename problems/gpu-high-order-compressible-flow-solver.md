---
id: gpu-high-order-compressible-flow-solver
title: High-order GPU solver for compressible flow
short: A high-order method for fast gas flow and turbulence on a graphics card, accurate enough to match established reference solutions.
field: methods
tags:
- high-order
- compressible-flow
- discontinuous-galerkin
- gpu
- cfd
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Aerodynamics and aeroacoustics teams could resolve shocks and turbulence at high accuracy on a single GPU node, instead of tuning coarse grids to fit cluster time.
target:
- metric: Error in the kinetic energy decay of the Taylor–Green vortex at Reynolds number 1600, against published reference data at the same resolution
  goal: ≤ 2%
- metric: Measured convergence order on smooth manufactured solutions over held-out grids, for a design order of 4
  goal: ≥ 3.8
- metric: Wall time for a run of 10⁸ degrees of freedom to 1 s of simulated time, one H100 GPU
  goal: ≤ 12 h
- metric: Licence of the code
  goal: OSI-approved, builds from source
compute: One H100 GPU for testing and timing, plus a multi-core CPU node for reference runs. Large meshes need tens of gigabytes of memory.
starting_points:
- name: PyFR
  url: https://github.com/PyFR/PyFR
  note: A high-order flow solver built for GPUs, the closest open reference point for this problem.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Gas flowing at high speed, such as air over a wing or through an engine, forms shocks and thin layers of turbulence. Getting these right needs fine detail, and standard low-order methods need very fine grids to reach it. High-order methods use more accurate local approximations, so they reach the same accuracy on far fewer points. They are harder to build, and their advantage depends on how well the code is written.

GPU implementation is the difficult part. High-order methods do more arithmetic per data point, which suits graphics cards, but they need careful handling of shocks, where the solution is not smooth and the method can oscillate. Turbulent cases also push the solver to stay stable over long runs.

The problem asks for a GPU high-order solver for compressible flow that reproduces reference results on smooth and turbulent test cases, keeps its design accuracy, and runs a large case on one graphics card in hours.

## Why it matters

Aerodynamics and aeroacoustics engineers simulate airflow around aircraft, rotors and engine components. On day one, an engineer would run a new geometry through the solver, check the predicted surface pressure against a reference case, and decide whether the design is worth a wind-tunnel test.

## The benchmark

Status: **needed**.

The reference is published data from established high-order and spectral codes on standard cases: the Taylor–Green vortex at several Reynolds numbers, and a supersonic shock case. The benchmark also includes manufactured smooth solutions on grids that the keepers refine after the code is frozen. The harness reports the decay-rate error, convergence order on the held-out grids, and wall time for a 10⁸-degree-of-freedom case on one H100 GPU.

## What exists today

Several open high-order flow codes exist, including GPU-enabled ones, and they are used in research. They perform well on smooth flows. Shock capturing and long turbulent runs are harder, and accuracy varies across test cases. Published results often cover specific cases, so codes are hard to compare on the same held-out tests.

## Where to start

Start with a smooth advection test and check the convergence order before adding physics. Add the Euler equations and test on a shock tube. Then move to the Taylor–Green vortex, comparing kinetic energy decay with the published reference. Port the element operators to the GPU first, since they dominate cost, and keep the shock sensor separate so it can be tuned. Use the held-out grids only at the end.

## What counts

Meeting the convergence, vortex decay and speed lines earns full credit. Partial credit goes to a solver that meets the convergence line on smooth problems, or one that runs the turbulent case on a smaller grid but misses the time line.
