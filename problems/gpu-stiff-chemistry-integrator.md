---
id: gpu-stiff-chemistry-integrator
title: Stiff chemistry integrator for many reacting cells on a GPU
short: A fast way to solve the stiff chemistry equations for millions of small reacting cells at once on a graphics card.
field: fluids
tags:
- combustion
- gpu
- stiff-ode
- chemical-kinetics
- solver
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Reacting-flow codes could use detailed chemistry in every cell of a large simulation, instead of falling back on crude approximations to save time.
target:
- metric: Relative error in species mass fractions vs a CPU reference solver (CVODE), same mechanism, 10⁵ reactor cells
  goal: ≤ 1 × 10⁻⁴
- metric: Wall time for 10⁵ homogeneous reactors, 53-species mechanism, 1000 time steps, one H100 GPU
  goal: ≤ 5 min
- metric: Speed-up over the same case on one 64-core CPU node
  goal: ≥ 20×
compute: One GPU workstation for development, then minutes to hours per benchmark run.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Chemical reactions in a flame or engine are described by stiff equations. Some reactions finish in nanoseconds while others take milliseconds, so the solver must take tiny steps and track which species are changing fastest. In a large simulation this chemistry is solved in every cell at every time step, often millions of cells, and it is usually the most expensive part of the run.

Graphics cards can do many small calculations at once, but stiff solvers are built around branching, sparse linear algebra and adaptive steps that suit a CPU. The problem asks for a solver written to run one reactor per thread or per block on a GPU, with the accuracy of a trusted CPU code. It must handle mechanisms with dozens to hundreds of species.

## Why it matters

Engine and gas turbine designers, and teams building reacting-flow codes. On day one a team would switch on detailed chemistry in a full three-dimensional simulation and see how much the flame structure changes, rather than tuning a simplified model.

## The benchmark

Status: **needed**.

Reference answers come from a CPU stiff solver, CVODE, on the same mechanism and initial conditions. Held-out part: initial states, equivalence ratios and pressures that are not used during development and are generated after the code is frozen. Reference hardware is one H100 GPU for the speed test and one 64-core CPU node for the baseline. The harness reports the worst case species error and total wall time.

## What exists today

Open CPU solvers, including the SUNDIALS suite and the stiff solvers in Cantera, are accurate and widely used. Some GPU chemistry packages exist, mostly for small mechanisms or for research use. Few are general, well tested across mechanisms with hundreds of species, and easy to link into an existing flow solver. GPU speed-ups are often reported for one mechanism and one case only.

## Where to start

Start with a small mechanism such as hydrogen. Write a single-cell implicit solver with an analytic Jacobian built from the mechanism, and check it against CVODE at tight tolerance. Then batch many cells so each GPU thread runs one cell, and look at memory access patterns for the Jacobian. Add a sparse linear solve only once the dense version is correct. Measure speed and error as the cell count grows, and move to a larger mechanism once the small case matches the reference.

## What counts

Meeting all three targets earns full credit. A solver that is accurate on the hydrogen mechanism and at least 5× faster than the CPU baseline on a larger mechanism earns partial credit.
