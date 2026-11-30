---
id: gpu-foam-coarsening-vertex-model-3d
title: A GPU model of foam bubbles growing and merging in 3D
short: A fast computer model of how the bubbles in a three-dimensional foam change shape and size over time.
field: soft-matter
tags:
- foam
- coarsening
- vertex-model
- gpu
- bubbles
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Foam scientists could predict how a foam will coarsen over months, which sets its texture and shelf life, without waiting for a sample to age.
target:
- metric: Mean bubble volume growth against the von Neumann law for 2D foams and against published 3D coarsening data, relative error on the coarsening rate
  goal: ≤ 10 %
- metric: Equilibrium energy of a small random foam against Surface Evolver, a trusted minimal-surface code, on 50 fresh starting foams
  goal: Within 1 % in every case
- metric: Wall time for 10 000 bubbles coarsening over 1000 simulated time units, one H100 GPU
  goal: ≤ 2 h
compute: One H100 GPU for a large run of a few hours, and a laptop for small checks. Calibration needs a moderate number of runs with different gas diffusion rates.
starting_points:
- name: Surface Evolver
  url: https://kenbrakke.com/evolver/
  note: A well-known minimal-surface code used to find equilibrium foam shapes, and a good reference for the energy checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A foam is a packed set of gas bubbles. Its bubbles are never all the same size. Gas slowly passes from small bubbles to large ones through the thin films between them, so the foam coarsens over time. The rate depends on the gas, the liquid and the way the films meet along the channels. In a dry foam, the bubbles become polyhedra with flat faces meeting at fixed angles.

The classic model treats the foam as a network of vertices and edges and moves them to lower the total surface energy. In three dimensions, the geometry is much harder to track than in two. Topology changes when a film shrinks to zero and disappears, and each event must be found and handled. Mean-field theories predict the growth law, but they often miss the spread of sizes.

The ask is a GPU vertex model that tracks coarsening in 3D, reproduces the equilibrium shapes of a trusted code, and gives the coarsening rate in agreement with theory and experiment.

## Why it matters

Food and cosmetics makers would use it to predict how a foam will change in a bottle or on a shelf. Materials researchers would use it to design foams with set bubble size, such as lightweight structures and insulation.

## The benchmark

Status: **needed**.

The equilibrium check uses 50 random starting foams, generated after the code is frozen, relaxed by the trusted Surface Evolver code to the same energy minimum. The coarsening check compares the mean-volume growth rate with the von Neumann law in 2D and with published 3D coarsening measurements. The harness reports the energy error, the coarsening rate error and the wall time on the reference H100 GPU. The held-out foams are never used to fit any constant.

## What exists today

Surface Evolver finds equilibrium shapes well but is not built for long coarsening runs. Vertex models in research codes handle growth in 2D well, but 3D topology changes are harder to make reliable and fast. Several research codes exist, but few are released as tested, general tools. The gap is speed and robustness in 3D, not the basic physics.

## Where to start

Start with a vertex model in which the film energy is the sum of area terms, and relax the vertices with a gradient method. Add a diffusion step between bubbles that sets the growth rate. Handle topology changes by a clear set of rules, and test each rule on a small case against the energy reference. Port the most expensive loops to the GPU only after the CPU version passes all checks.

## What counts

A model that meets all three lines earns full credit. Partial credit goes to a correct 2D coarsening model that meets the first line, or to a 3D model that passes the energy check but is too slow to meet the timing line.
